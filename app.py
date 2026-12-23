import ast
import json
import os
import sqlite3
import time
import uuid

import cv2
import numpy as np
import onnxruntime as ort
from flask import Flask, render_template, request

app = Flask(__name__)

# =====================================================================
# 1. KONFIGURASI PATH, FOLDER & MODEL ONNX (RINGAN TANPA PYTORCH)
# =====================================================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'database', 'satwa.db')
ONNX_PATH = os.path.join(BASE_DIR, 'models', 'best.onnx')
NAMES_PATH = os.path.join(BASE_DIR, 'models', 'class_names.json')
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static')

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # Maks 16 MB per upload
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Pengaturan ONNX Runtime hemat RAM (aman untuk Render Free 512 MB)
sess_options = ort.SessionOptions()
sess_options.intra_op_num_threads = 1
sess_options.inter_op_num_threads = 1
sess_options.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_BASIC

session = ort.InferenceSession(
    ONNX_PATH,
    sess_options=sess_options,
    providers=['CPUExecutionProvider']
)
INPUT_NAME = session.get_inputs()[0].name
INPUT_SHAPE = session.get_inputs()[0].shape
IMG_SIZE = int(INPUT_SHAPE[2]) if isinstance(INPUT_SHAPE[2], int) else 640


def load_class_names():
    """Memuat pemetaan ID -> nama kelas dari class_names.json atau metadata ONNX."""
    if os.path.exists(NAMES_PATH):
        with open(NAMES_PATH, 'r', encoding='utf-8') as f:
            raw = json.load(f)
        return {int(k): v for k, v in raw.items()}

    meta = session.get_modelmeta().custom_metadata_map
    if 'names' in meta:
        parsed = ast.literal_eval(meta['names'])
        return {int(k): v for k, v in parsed.items()}

    raise RuntimeError("Daftar nama kelas tidak ditemukan. Jalankan export_onnx.py terlebih dahulu.")


CLASS_NAMES = load_class_names()


def bersihkan_gambar_lama(batas_detik=900):
    """Menghapus foto sementara hasil deteksi yang lebih lama dari 15 menit."""
    sekarang = time.time()
    try:
        for nama in os.listdir(UPLOAD_FOLDER):
            if nama.startswith(('tangkapan_', 'terdeteksi_')) and nama.endswith('.jpg'):
                path_file = os.path.join(UPLOAD_FOLDER, nama)
                if os.path.isfile(path_file) and (sekarang - os.path.getmtime(path_file)) > batas_detik:
                    os.remove(path_file)
    except OSError:
        pass


# =====================================================================
# 2. FUNGSI PREPROCESSING, INFERENSI ONNX & GAMBAR BOUNDING BOX
# =====================================================================
def letterbox(img, new_shape=640, color=(114, 114, 114)):
    """Mengubah ukuran gambar ke 640x640 sambil menjaga rasio aspek (standar YOLOv8)."""
    h, w = img.shape[:2]
    scale = min(new_shape / h, new_shape / w)
    new_w, new_h = int(round(w * scale)), int(round(h * scale))
    pad_w = (new_shape - new_w) / 2
    pad_h = (new_shape - new_h) / 2

    resized = cv2.resize(img, (new_w, new_h), interpolation=cv2.INTER_LINEAR)
    top, bottom = int(round(pad_h - 0.1)), int(round(pad_h + 0.1))
    left, right = int(round(pad_w - 0.1)), int(round(pad_w + 0.1))

    padded = cv2.copyMakeBorder(
        resized, top, bottom, left, right, cv2.BORDER_CONSTANT, value=color
    )
    return padded, scale, left, top


def deteksi_onnx(image_path, conf_thres=0.70, iou_thres=0.45):
    """Menjalankan inferensi YOLOv8n ONNX dan mengembalikan daftar deteksi + gambar ber-box."""
    img_bgr = cv2.imread(image_path)
    if img_bgr is None:
        return [], None

    # Perkecil foto resolusi sangat besar (kamera HP 12MP+) agar hemat RAM
    h0, w0 = img_bgr.shape[:2]
    max_dim = 1280
    if max(h0, w0) > max_dim:
        rasio = max_dim / max(h0, w0)
        img_bgr = cv2.resize(
            img_bgr, (int(w0 * rasio), int(h0 * rasio)), interpolation=cv2.INTER_AREA
        )
        h0, w0 = img_bgr.shape[:2]

    # Preprocessing sesuai standar YOLOv8
    padded, scale, pad_x, pad_y = letterbox(img_bgr, new_shape=IMG_SIZE)
    img_rgb = cv2.cvtColor(padded, cv2.COLOR_BGR2RGB)
    blob = img_rgb.astype(np.float32) / 255.0
    blob = np.transpose(blob, (2, 0, 1))
    blob = np.expand_dims(blob, axis=0)

    # Inferensi ONNX Runtime
    outputs = session.run(None, {INPUT_NAME: blob})
    preds = np.squeeze(outputs[0])  # Bentuk (4 + num_classes, 8400)
    if preds.ndim == 2 and preds.shape[0] < preds.shape[1]:
        preds = preds.T  # Ubah menjadi (8400, 4 + num_classes)

    boxes_raw = preds[:, :4]
    class_scores = preds[:, 4:]
    class_ids = np.argmax(class_scores, axis=1)
    confidences = class_scores[np.arange(len(class_scores)), class_ids]

    # Saring berdasarkan ambang batas akurasi minimal (70%)
    mask = confidences >= conf_thres
    if not np.any(mask):
        return [], None

    boxes_raw = boxes_raw[mask]
    class_ids = class_ids[mask]
    confidences = confidences[mask]

    # Konversi (cx, cy, w, h) -> koordinat asli (x1, y1, x2, y2)
    x1 = np.clip((boxes_raw[:, 0] - boxes_raw[:, 2] / 2 - pad_x) / scale, 0, w0)
    y1 = np.clip((boxes_raw[:, 1] - boxes_raw[:, 3] / 2 - pad_y) / scale, 0, h0)
    x2 = np.clip((boxes_raw[:, 0] + boxes_raw[:, 2] / 2 - pad_x) / scale, 0, w0)
    y2 = np.clip((boxes_raw[:, 1] + boxes_raw[:, 3] / 2 - pad_y) / scale, 0, h0)

    # Format [x, y, w, h] untuk Non-Maximum Suppression (NMS)
    nms_boxes = np.stack([x1, y1, x2 - x1, y2 - y1], axis=1).tolist()
    indices = cv2.dnn.NMSBoxes(nms_boxes, confidences.tolist(), conf_thres, iou_thres)
    if len(indices) == 0:
        return [], None

    indices = np.array(indices).flatten()
    detections = []
    for idx in indices:
        cid = int(class_ids[idx])
        detections.append({
            'class_id': cid,
            'class_name': CLASS_NAMES.get(cid, str(cid)),
            'conf': float(confidences[idx]) * 100.0,
            'box': (int(x1[idx]), int(y1[idx]), int(x2[idx]), int(y2[idx]))
        })

    # Urutkan dari skor confidence tertinggi
    detections.sort(key=lambda d: d['conf'], reverse=True)

    # Gambar bounding box dan label pada citra hasil
    img_out = img_bgr.copy()
    thickness = max(2, int(round(min(h0, w0) / 300)))
    font_scale = max(0.55, min(h0, w0) / 900.0)

    for det in detections:
        bx1, by1, bx2, by2 = det['box']
        label_text = f"{det['class_name']} {det['conf'] / 100.0:.2f}"
        warna_box = (34, 139, 34)  # Hijau konservasi (BGR)

        cv2.rectangle(img_out, (bx1, by1), (bx2, by2), warna_box, thickness)
        (tw, th), baseline = cv2.getTextSize(
            label_text, cv2.FONT_HERSHEY_SIMPLEX, font_scale, max(1, thickness - 1)
        )
        y_label_top = max(0, by1 - th - baseline - 8)
        cv2.rectangle(
            img_out,
            (bx1, y_label_top),
            (min(w0, bx1 + tw + 10), by1),
            warna_box,
            -1
        )
        cv2.putText(
            img_out,
            label_text,
            (bx1 + 5, max(th + 4, by1 - baseline - 4)),
            cv2.FONT_HERSHEY_SIMPLEX,
            font_scale,
            (255, 255, 255),
            max(1, thickness - 1),
            cv2.LINE_AA
        )

    return detections, img_out


# =====================================================================
# 3. FUNGSI PENARIKAN DATA SQLITE
# =====================================================================
def get_satwa_data(class_name):
    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        nama_bersih = class_name.replace('_', ' ')
        query = "SELECT * FROM satwa WHERE label_ai = ? OR nama_indonesia = ?"
        cursor.execute(query, (class_name, nama_bersih))
        data = cursor.fetchone()

        return dict(data) if data else None
    except Exception as e:
        print(f"Error Database (satwa): {e}")
        return None
    finally:
        if conn:
            conn.close()


def get_referensi_satwa(label_ai):
    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        query = """
            SELECT * FROM referensi_satwa
            WHERE label_ai = ?
            ORDER BY tahun DESC, id_referensi ASC
        """
        cursor.execute(query, (label_ai,))
        rows = cursor.fetchall()

        return [dict(row) for row in rows]
    except sqlite3.OperationalError:
        return []
    except Exception as e:
        print(f"Error Database (referensi_satwa): {e}")
        return []
    finally:
        if conn:
            conn.close()


def get_riwayat_konservasi(label_ai):
    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        query = """
            SELECT urutan, tahun, status_iucn, keterangan
            FROM riwayat_konservasi
            WHERE label_ai = ?
            ORDER BY urutan ASC, id_riwayat ASC
        """
        cursor.execute(query, (label_ai,))
        rows = cursor.fetchall()

        return [dict(row) for row in rows]
    except sqlite3.OperationalError:
        return []
    except Exception as e:
        print(f"Error Database (riwayat_konservasi): {e}")
        return []
    finally:
        if conn:
            conn.close()


# =====================================================================
# 4. ROUTE HALAMAN UTAMA (INDEX)
# =====================================================================
@app.route('/')
def index():
    return render_template('index.html')


# =====================================================================
# 5. ROUTE PROSES DETEKSI & HALAMAN RINGKASAN
# =====================================================================
@app.route('/deteksi', methods=['POST'])
def deteksi():
    bersihkan_gambar_lama()

    file = request.files.get('file_gambar')
    if not file or file.filename == '':
        file = request.files.get('file_gambar_galeri')

    if not file or file.filename == '':
        return render_template('tips.html')

    uid = uuid.uuid4().hex[:10]
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], f'tangkapan_{uid}.jpg')
    file.save(filepath)

    try:
        detections, img_with_box = deteksi_onnx(filepath, conf_thres=0.70, iou_thres=0.45)
    finally:
        if os.path.exists(filepath):
            os.remove(filepath)

    if not detections or img_with_box is None:
        return render_template('tips.html')

    top = detections[0]
    conf = top['conf']
    class_name = top['class_name']

    hasil_filename = f'terdeteksi_{uid}.jpg'
    hasil_filepath = os.path.join(app.config['UPLOAD_FOLDER'], hasil_filename)
    cv2.imwrite(hasil_filepath, img_with_box)

    data_edukasi = get_satwa_data(class_name)

    return render_template(
        'hasil.html',
        conf=conf,
        gambar_hasil=hasil_filename,
        data=data_edukasi,
        class_name=class_name
    )


# =====================================================================
# 6. ROUTE HALAMAN ENSIKLOPEDIA PENUH
# =====================================================================
@app.route('/ensiklopedia/<class_name>')
def ensiklopedia(class_name):
    data_edukasi = get_satwa_data(class_name)

    if data_edukasi:
        label_db = data_edukasi['label_ai']
        data_referensi = get_referensi_satwa(label_db)
        data_riwayat = get_riwayat_konservasi(label_db)
        return render_template(
            'ensiklopedia.html',
            data=data_edukasi,
            referensi=data_referensi,
            riwayat_konservasi=data_riwayat,
            class_name=class_name
        )
    else:
        return render_template('tips.html')


# =====================================================================
# 7. MENJALANKAN SERVER APLIKASI
# =====================================================================
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
