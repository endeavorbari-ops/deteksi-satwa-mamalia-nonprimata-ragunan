# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_bajing_tiga_warna():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'bajing_tiga_warna',
            'Bajing Tiga Warna',
            "Prevost's Squirrel",
            'Callosciurus prevostii',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Rodentia | Famili: Sciuridae | Genus: Callosciurus | Spesies: Callosciurus prevostii',

            # 6-9: 4 Data ringkasan
            'Tajuk pepohonan hutan hujan tropis primer, hutan sekunder, dan perkebunan di Sumatera, Kalimantan, Sulawesi, serta Semenanjung Malaysia.',
            'Omnivora pemakan buah-buahan, biji-bijian, bunga, tunas daun, serta serangga kecil.',
            'Least Concern (LC) — Risiko Rendah (IUCN Red List)',
            'Bajing pohon berukuran sedang yang sangat mencolok berkat perpaduan tiga warna kontras pada tubuhnya: punggung hitam pekat, sisi tubuh putih bersih, dan perut cokelat kemerahan cerah.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Bajing Tiga Warna dikenal sebagai salah satu spesies bajing dengan corak warna terindah di dunia. '
                'Panjang tubuhnya berkisar 20–27 cm dengan ekor lebat hampir sama panjangnya (20–27 cm) dan berat badan sekitar 250–500 gram. '
                'Ciri khas utamanya adalah pola tiga warna yang tegas dan kontras: bagian kepala, punggung, dan ekor berwarna hitam mengilap, bagian sisi panggul hingga pipi bergaris putih bersih, serta bagian dada dan perut berwarna cokelat kemerahan (oranye kastanye).'
            ),
            # 11. habitat_persebaran
            (
                'Satwa ini tersebar luas di kawasan Asia Tenggara, meliputi Semenanjung Malaysia, Thailand selatan, serta Indonesia (Pulau Sumatera, Kalimantan, Bangka, Belitung, dan populasi introduksi di Sulawesi). '
                'Mereka menghuni lapisan tajuk atas hingga menengah di hutan hujan tropis primer, hutan sekunder, hingga kebun buah dan perkebunan yang masih memiliki pepohonan tinggi.'
            ),
            # 12. pola_hidup
            (
                'Bajing Tiga Warna adalah hewan arboreal yang menghabiskan hampir seluruh hidupnya di atas pepohonan dan sangat jarang turun ke lantai hutan. '
                'Mereka aktif pada siang hari (diurnal), terutama pagi dan sore hari saat mencari makan, dan umumnya hidup menyendiri atau berpasangan.'
            ),
            # 13. perilaku_karakter
            (
                'Bajing ini sangat lincah, gesit, dan selalu waspada. '
                'Mereka mampu berlari cepat menyusuri dahan sempit dan melompat jauh antarpohon dengan akurat. '
                'Di malam hari atau saat hujan lebat, mereka beristirahat di dalam sarang berbentuk bola yang dibuat dari ranting, lumut, dan dedaunan di cabang pohon tinggi atau lubang kayu.'
            ),
            # 14. komunikasi_sosial
            (
                'Ketika melihat bahaya atau menjaga pohon buah favoritnya, Bajing Tiga Warna mengeluarkan suara panggilan peringatan berupa celotehan nyaring berulang-ulang sambil mengibaskan ekor lebatnya naik-turun. '
                'Gerakan ekor tersebut juga berfungsi sebagai sinyal visual bagi bajing lain sekaligus mengecoh predator.'
            ),
            # 15. makanan_strategi
            (
                'Makanan utama Bajing Tiga Warna terdiri atas aneka buah-buahan hutan (seperti ara, rambutan hutan, dan durian), biji-bijian keras, bunga, pucuk daun, serta tambahan protein dari serangga, rayap, dan telur burung. '
                'Gigi seri depannya yang sangat kuat dan tajam memudahkan mereka mengupas kulit buah dan memecah cangkang biji yang keras.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Ekor panjang berbulu lebat bekerja sebagai alat penyeimbang sekaligus kemudi saat melompat jauh di ketinggian tajuk pohon. '
                'Cakar melengkung tajam dan pergelangan kaki belakang yang lentur memungkinkannya memanjat serta menuruni batang pohon vertikal dengan posisi kepala menghadap ke bawah.'
            ),
            # 17. reproduksi_siklus
            (
                'Bajing Tiga Warna dapat berkembang biak sepanjang tahun dengan puncak tertentu mengikuti musim buah. '
                'Masa kehamilan berlangsung sekitar 40–48 hari dan induk melahirkan 1 hingga 3 ekor anak di dalam sarang pohon yang hangat. '
                'Anak bajing lahir dalam kondisi buta dan belum berbulu, lalu dirawat induknya selama beberapa minggu hingga cukup lincah menjelajahi dahan sendiri.'
            ),
            # 18. predator_ancaman
            (
                'Predator alaminya di tajuk hutan antara lain burung elang, burung hantu, ular pohon, musang, dan macan dahan. '
                'Sementara itu, ancaman dari aktivitas manusia mencakup penebangan hutan, alih fungsi lahan menjadi perkebunan monokultur, serta penangkapan liar untuk diperdagangkan sebagai hewan peliharaan eksotis.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Bajing Tiga Warna dalam kategori Risiko Rendah atau Least Concern (LC) karena wilayah sebarannya masih cukup luas dan mampu beradaptasi di hutan sekunder maupun kebun buah, meski tren populasinya tetap perlu dipantau akibat penyusutan hutan dan perdagangan satwa.'
            ),
            # 20. peran_ekosistem
            (
                'Sebagai pemakan buah dan biji yang aktif berpindah antar-pohon, Bajing Tiga Warna berperan penting sebagai agen penyebar biji pohon hutan serta membantu mengendalikan populasi serangga di kanopi.'
            ),
            # 21. fakta_unik
            (
                '• Sering keliru disebut tupai: Meski masyarakat kerap memanggilnya tupai, secara ilmiah hewan ini adalah bajing (pengerat/Rodentia), bukan tupai pemakan serangga (Scandentia).\n'
                '• Penampilan bak pelukis: Tiga warna kontras (hitam, putih, dan merah bata) membuatnya langsung mencolok di antara dedaunan hijau.\n'
                '• Gigi tak pernah berhenti tumbuh: Seperti pengerat lain, gigi depannya tumbuh seumur hidup sehingga harus terus dipakai mengerat biji keras.\n'
                '• Ahli akrobat kanopi: Bisa melompat beberapa meter antar-cabang pohon dengan bantuan ekor lebatnya sebagai penyeimbang.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Di kebun binatang, Bajing Tiga Warna membutuhkan kandang vertikal yang luas dengan banyak dahan melintang, tali panjatan, kotak sarang tertutup di bagian atas, serta variasi pakan buah segar, kacang-kacangan bercangkang, dan serangga untuk menjaga kesehatan gigi dan menyalurkan energi alaminya.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('bajing_tiga_warna',))

        riwayat_konservasi_list = [
            ('bajing_tiga_warna', 1, '1996', 'Lower Risk / Least Concern', 'Risiko Rendah'),
            ('bajing_tiga_warna', 2, '2008', 'Least Concern', 'Risiko Rendah'),
            ('bajing_tiga_warna', 3, '2016', 'Least Concern', 'Risiko Rendah'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('bajing_tiga_warna',))

        referensi_list = [
            (
                'bajing_tiga_warna', 'Status Konservasi IUCN',
                'IUCN Red List of Threatened Species', None,
                "Callosciurus prevostii (Prevost's Squirrel)",
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'bajing_tiga_warna', 'Taksonomi Mamalia',
                'Mammal Diversity Database (ASM)', 2025,
                'Callosciurus prevostii (Desmarest, 1822)',
                'American Society of Mammalogists',
                None, None, None,
                None,
                'https://www.mammaldiversity.org/',
                'Basis Data Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah',
                '2026-11-20'
            ),
            (
                'bajing_tiga_warna', 'Daftar Koleksi Lokal',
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
        print("Data Bajing Tiga Warna (bajing_tiga_warna) dan 3 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Bajing Tiga Warna: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_bajing_tiga_warna()
