# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_musang_luwak():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'musang_luwak',
            'Musang Luwak',
            'Asian Palm Civet',
            'Paradoxurus hermaphroditus',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Carnivora | Famili: Viverridae | Genus: Paradoxurus | Spesies: Paradoxurus hermaphroditus',

            # 6-9: 4 Data ringkasan
            'Hutan hujan tropis, hutan sekunder, kebun buah, perkebunan kopi/aren, hingga pemukiman rindang di Asia Selatan dan Asia Tenggara termasuk Indonesia.',
            'Omnivora dominan pemakan buah matang (terutama buah kopi, aren/kolang-kaling, pepaya, pisang, ara), nira, serangga, dan hewan kecil.',
            'Least Concern (LC) — Risiko Rendah (IUCN Red List)',
            'Musang pemanjat bertubuh ramping panjang berbulu abu-abu kecokelatan dengan corak garis dan bintik gelap di punggung, topeng putih-hitam di wajah, serta ekor panjang lebat berwarna gelap.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Musang Luwak atau Musang Pandan (Paradoxurus hermaphroditus) adalah mamalia pemanjat seukuran kucing besar bertubuh lebih panjang dengan kaki agak pendek. '
                'Panjang kepala dan tubuhnya sekitar 45–60 cm dengan ekor panjang 40–55 cm dan berat badan berkisar 2–5 kg. '
                'Bulunya berwarna abu-abu kecokelatan kasar dengan deretan garis dan bintik hitam di punggung, ekor panjang berwarna gelap tanpa cincin, serta pola wajah khas mirip topeng dengan bercak putih di dahi, bawah mata, dan sisi moncong.'
            ),
            # 11. habitat_persebaran
            (
                'Musang Luwak tersebar sangat luas di Asia Selatan dan Asia Tenggara, termasuk hampir seluruh kepulauan Indonesia (Sumatera, Jawa, Kalimantan, Bali, hingga Nusa Tenggara dan Sulawesi). '
                'Mereka sangat adaptif—menghuni hutan primer, hutan sekunder, perkebunan buah dan kopi, kebun pohon aren, hingga pepohonan rindang dan atap bangunan di pinggiran kota.'
            ),
            # 12. pola_hidup
            (
                'Satwa ini bersifat nokturnal (aktif pada malam hari) dan sebagian besar menghabiskan waktunya di atas dahan pohon (arboreal). '
                'Pada siang hari mereka tidur nyenyak di lubang pohon, pelepah pohon palem atau aren, maupun celah atap yang gelap. '
                'Musang Luwak dewasa umumnya hidup menyendiri kecuali saat musim kawin atau induk bersama anak.'
            ),
            # 13. perilaku_karakter
            (
                'Musang Luwak adalah pemanjat yang sangat gesit dan cekatan meniti ranting kecil maupun kabel di malam hari. '
                'Mereka memiliki penciuman luar biasa tajam untuk memilih hanya buah-buahan yang paling matang dan manis di puncak pohon.'
            ),
            # 14. komunikasi_sosial
            (
                "Musang Luwak dikenal luas dengan julukan 'musang pandan' karena kelenjar aroma di dekat pangkal ekornya mengeluarkan bau harum khas menyerupai daun pandan wangi untuk menandai wilayah di sepanjang dahan. "
                'Saat terganggu atau bertemu saingan, mereka mengeluarkan desisan, geraman, hingga jeritan tajam.'
            ),
            # 15. makanan_strategi
            (
                'Meski termasuk ordo Carnivora, menu utama Musang Luwak didominasi buah-buahan berdaging lunak dan manis seperti buah kopi matang, buah aren, pisang, pepaya, mangga, jambu, dan buah ara (Ficus), ditambah nira bunga aren, serangga, kadal, serta tikus kecil. '
                'Biji buah yang keras seperti biji kopi tidak tercerna sehingga keluar utuh bersama kotorannya.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Cakar melengkung tajam yang sebagian dapat ditarik masuk, telapak kaki lembut anti-selip, serta ekor panjang penyeimbang membuat Musang Luwak mahir memanjat pohon tinggi di kegelapan malam. '
                'Sifat makannya yang sangat fleksibel menjadikannya salah satu mamalia liar paling sukses beradaptasi di dekat lingkungan manusia.'
            ),
            # 17. reproduksi_siklus
            (
                'Musang Luwak dapat berkembang biak sepanjang tahun. '
                'Masa kehamilan berlangsung sekitar 60–65 hari dan induk melahirkan 2 hingga 4 ekor anak di lubang pohon atau celah sarang yang terlindung. '
                'Anak luwak lahir dengan mata tertutup, mulai membuka mata sekitar dua minggu kemudian, dan diasuh induknya hingga mandiri.'
            ),
            # 18. predator_ancaman
            (
                'Predator alaminya meliputi ular sanca, burung hantu besar, dan kucing hutan besar. '
                'Ancaman dari manusia mencakup perburuan untuk konsumsi, penangkapan massal untuk industri produksi kopi luwak dalam kandang sempit (yang kerap memicu masalah kesejahteraan satwa serius), serta konflik dengan pemilik kebun atau peternak unggas.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Musang Luwak (Paradoxurus hermaphroditus) dalam kategori Risiko Rendah atau Least Concern (LC) karena sebarannya sangat luas dan kemampuannya beradaptasi tinggi, namun praktik penangkapan liar untuk produksi kopi luwak tetap menjadi perhatian serius organisasi kesejahteraan satwa.'
            ),
            # 20. peran_ekosistem
            (
                'Musang Luwak adalah penyebar biji alami yang sangat penting bagi hutan tropis dan pohon aren (enau). '
                'Biji buah yang melewati sistem pencernaannya—termasuk biji aren dan kopi—dibawa jauh dari pohon induk dan memiliki peluang tumbuh lebih tinggi.'
            ),
            # 21. fakta_unik
            (
                '• Beraroma seperti daun pandan: Kelenjar baunya menghasilkan aroma khas mirip pandan sehingga kerap disebut musang pandan.\n'
                '• Pencipta kopi luwak alami: Musang Luwak hanya memilih buah kopi paling matang; enzim di perutnya memfermentasi kulit buah sebelum biji kopi keluar utuh.\n'
                '• Penanam pohon aren alami: Banyak pohon aren (enau) liar di hutan dan lereng bukit Indonesia tumbuh dari biji yang disebarkan oleh Musang Luwak.\n'
                '• Bukan kucing maupun tikus: Secara ilmiah, musang masuk keluarga tersendiri yaitu Viverridae.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Di kebun binatang, Musang Luwak membutuhkan kandang bertingkat tinggi yang luas dengan banyak cabang pohon, tali panjatan, kotak tidur gelap di ketinggian untuk beristirahat di siang hari, serta variasi buah-buahan segar dan protein hewani seimbang—jauh berbeda dari kandang sempit berjeruji yang merusak kesejahteraannya.'
            )
        )

        cursor.execute('''
            INSERT OR REPLACE INTO satwa (
                label_ai, nama_indonesia, nama_inggris, nama_ilmiah,
                klasifikasi_taksonomi, ringkasan_habitat,
                ringkasan_makanan, ringkasan_status, ringkasan_ciri,
                ciri_fisik, habitat_persebaran, pola_hidup,
                perilaku_karakter, komunikasi_sosial,
                makanan_strategi, kemampuan_adaptasi,
                reproduksi_siklus, predator_ancaman,
                status_konservasi, peran_ekosistem,
                fakta_unik, kesejahteraan_satwa
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', data_satwa)

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('musang_luwak',))

        riwayat_konservasi_list = [
            ('musang_luwak', 1, '1996', 'Lower Risk / Least Concern', 'Risiko Rendah'),
            ('musang_luwak', 2, '2008', 'Least Concern', 'Risiko Rendah'),
            ('musang_luwak', 3, '2016', 'Least Concern', 'Risiko Rendah'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('musang_luwak',))

        referensi_list = [
            (
                'musang_luwak', 'Status Konservasi IUCN',
                'IUCN Red List of Threatened Species', None,
                'Paradoxurus hermaphroditus (Common Palm Civet)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'musang_luwak', 'Taksonomi Mamalia',
                'Mammal Diversity Database (ASM)', 2025,
                'Paradoxurus hermaphroditus (Pallas, 1777)',
                'American Society of Mammalogists',
                None, None, None,
                None,
                'https://www.mammaldiversity.org/',
                'Basis Data Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah',
                '2026-11-20'
            ),
            (
                'musang_luwak', 'Daftar Koleksi Lokal',
                'Taman Margasatwa Ragunan', 2025,
                'Data Satwa Mamalia Non Primata per Desember 2025',
                'Taman Margasatwa Ragunan',
                None, None, None,
                None,
                'https://ragunanzoo.jakarta.go.id/info-pengunjung/data-satwa/',
                'Institusi Konservasi Lokal',
                'identitas, nama_ilmiah',
                '2026-11-20'
            ),
        ]

        cursor.executemany('''
            INSERT INTO referensi_satwa (
                label_ai, kategori_informasi, penulis, tahun, judul_artikel,
                nama_jurnal, volume, nomor, halaman, doi, url,
                jenis_sumber, bagian_yang_didukung, tanggal_akses
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', referensi_list)

        conn.commit()
        print("Data Musang Luwak (musang_luwak) dan 3 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Musang Luwak: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_musang_luwak()
