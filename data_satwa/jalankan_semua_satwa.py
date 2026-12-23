# -*- coding: utf-8 -*-
"""
Skrip bantu untuk menjalankan seluruh file data_*.py di dalam folder data_satwa/ sekaligus.
Cara pakai (dari folder root proyek skripsi-yolov8):
    python data_satwa/jalankan_semua_satwa.py
"""
import glob
import os
import subprocess
import sys


def jalankan_semua():
    folder_ini = os.path.dirname(os.path.abspath(__file__))
    daftar_file = sorted(glob.glob(os.path.join(folder_ini, 'data_*.py')))

    if not daftar_file:
        print("Tidak ditemukan file data_*.py di folder ini.")
        return

    print(f"Menemukan {len(daftar_file)} file data satwa. Memulai proses input ke satwa.db...\n")
    berhasil = 0
    gagal = []

    for filepath in daftar_file:
        nama_file = os.path.basename(filepath)
        try:
            hasil = subprocess.run(
                [sys.executable, filepath],
                capture_output=True,
                text=True,
                check=True,
            )
            print(f"[OK] {nama_file} -> {hasil.stdout.strip()}")
            berhasil += 1
        except subprocess.CalledProcessError as e:
            print(f"[GAGAL] {nama_file}: {e.stderr.strip() or e.stdout.strip()}")
            gagal.append(nama_file)

    print(f"\nSelesai! Berhasil: {berhasil}/{len(daftar_file)} file.")
    if gagal:
        print("File yang gagal:", ", ".join(gagal))


if __name__ == '__main__':
    jalankan_semua()
