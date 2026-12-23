# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_rusa_tutul():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'rusa_tutul',
            'Rusa Tutul',
            'Chital (Spotted Deer)',
            'Axis axis',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Artiodactyla | Famili: Cervidae | Genus: Axis | Spesies: Axis axis',

            # 6-9: 4 Data ringkasan
            'Hutan gugur terbuka, tepi hutan, dan padang rumput berdekatan dengan air di Anak Benua India (serta diintroduksi di berbagai taman, termasuk Indonesia).',
            'Herbivora pemakan rumput hijau muda, tunas daun, bunga, dan buah hutan yang jatuh.',
            'Least Concern (LC) — Risiko Rendah (IUCN Red List, 2015)',
            'Rusa bertubuh anggun berwarna cokelat kemerahan keemasan yang dihiasi bintik-bintik putih cerah sepanjang hidupnya, disertai garis gelap di punggung dan bercak putih di tenggorokan.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Rusa Tutul atau Chital adalah salah satu spesies rusa terindah di dunia. Tinggi bahunya sekitar 75–95 cm dengan berat badan umumnya 45–85 kg pada jantan dan 30–50 kg pada betina. '
                'Ciri paling menonjol adalah bulu cokelat kemerahan cerah dengan deretan bintik putih yang tetap bertahan hingga dewasa (tidak hilang seperti pada rusa lain), garis cokelat gelap di sepanjang punggung, serta warna putih bersih di tenggorokan, perut, dan bawah ekor. '
                'Pejantan menumbuhkan ranggah ramping bercabang tiga berbentuk seperti kecapi yang dapat mencapai panjang sekitar 75 cm.'
            ),
            # 11. habitat_persebaran
            (
                'Rusa Tutul berasal dari Anak Benua India (India, Sri Lanka, Nepal, Bhutan, dan Bangladesh). '
                'Mereka sangat menyukai zona peralihan antara hutan terbuka dan padang rumput yang dekat dengan sumber air, serta menghindari hutan terlalu lebat maupun gurun gersang. '
                'Di Indonesia, Rusa Tutul banyak dipelihara di taman kota, kebun binatang, dan lingkungan Istana Bogor.'
            ),
            # 12. pola_hidup
            (
                'Rusa Tutul adalah satwa sangat sosial yang hidup dalam kawanan—biasanya berjumlah 5–20 ekor, namun dapat bergabung menjadi puluhan hingga lebih dari seratus ekor di padang rumput luas. '
                'Mereka aktif terutama pada pagi hari dan sore menjelang petang (krepuskular dan diurnal), lalu berteduh di bawah rindangnya pepohonan saat matahari paling terik.'
            ),
            # 13. perilaku_karakter
            (
                'Rusa Tutul bersifat gesit, lincah, dan selalu waspada. Saat merasa aman, kawanan ini tampak sangat tenang merumput bersama, '
                'namun begitu mendengar suara bahaya, mereka segera berlari kencang dengan lompatan anggun sambil menaikkan ekor putihnya. '
                'Di alam aslinya, Rusa Tutul sering terlihat merumput di bawah pohon yang ditempati kawanan monyet langur untuk memanfaatkan buah jatuh sekaligus sinyal bahaya dari atas pohon.'
            ),
            # 14. komunikasi_sosial
            (
                'Rusa Tutul memiliki suara peringatan berupa gonggongan nyaring bernada tinggi ketika melihat predator. '
                'Pejantan pada musim kawin mengeluarkan suara lenguhan keras untuk menarik perhatian betina dan menantang pejantan lain, selain berkomunikasi dengan kelenjar bau di dekat mata dan kuku.'
            ),
            # 15. makanan_strategi
            (
                'Rusa Tutul adalah herbivora yang lebih mengutamakan rumput hijau muda (grazer), tetapi juga memakan daun muda, ranting lunak, bunga, dan buah hutan yang jatuh ke tanah. '
                'Mereka sering berdiri dengan kedua kaki belakangnya untuk meraih dahan daun atau buah yang sedikit lebih tinggi.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Corak bintik putih di atas bulu cokelat keemasan menyamarkan tubuh rusa dengan sempurna di antara bayangan dedaunan dan berkas sinar matahari di tepi hutan. '
                'Hidup dalam kawanan besar juga memberikan banyak pasang mata dan telinga untuk mendeteksi pemangsa lebih cepat.'
            ),
            # 17. reproduksi_siklus
            (
                'Rusa Tutul dapat berkembang biak sepanjang tahun karena siklus pertumbuhan ranggah pejantan tidak selalu seragam. '
                'Setelah masa kehamilan sekitar 7–7,5 bulan (210–235 hari), induk biasanya melahirkan satu ekor anak (jarang kembar). '
                'Anak rusa cepat berdiri dan mulai ikut merumput bersama kawanan dalam beberapa minggu.'
            ),
            # 18. predator_ancaman
            (
                'Di habitat aslinya di India dan sekitarnya, Rusa Tutul adalah mangsa favorit Harimau Bengala, macan tutul, ajag, ular sanca, dan buaya. '
                'Ancaman lokal di beberapa wilayah meliputi perburuan dan persaingan pakan dengan ternak domestik, meski secara global populasinya tetap tangguh.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List (2015) menetapkan Rusa Tutul dalam kategori Risiko Rendah atau Least Concern (LC). '
                'Populasinya sangat melimpah di banyak taman nasional di India dan Nepal serta telah berhasil berkembang biak dengan baik di berbagai wilayah introduksi di dunia.'
            ),
            # 20. peran_ekosistem
            (
                'Rusa Tutul berperan menjaga keragaman padang rumput terbuka dan menjadi pilar utama penyedia mangsa bagi karnivora besar seperti Harimau Bengala dan macan tutul di Asia Selatan.'
            ),
            # 21. fakta_unik
            (
                '• Bintik putih seumur hidup: Berbeda dari kebanyakan rusa yang bintiknya hilang saat dewasa, tutul putih Rusa Tutul tetap menempel sepanjang hidupnya.\n'
                '• Bersahabat dengan monyet hutan: Di India, Rusa Tutul sering mengikuti kawanan monyet langur—langur menjatuhkan buah dan memberi tanda bahaya dari atas pohon, sementara rusa mengawasi penciuman predator di darat.\n'
                '• Sering menghiasi Istana Bogor: Rusa Tutul telah lama dikenal di Indonesia karena dipelihara di halaman Istana Kepresidenan Bogor sejak abad ke-19.\n'
                '• Perenang yang baik: Rusa Tutul tidak ragu menyeberangi sungai untuk mencari padang rumput baru atau menghindar dari predator.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Sebagai rusa yang hidup berkelompok di lahan terbuka, Rusa Tutul membutuhkan padang rumput cukup luas untuk berlari, pepohonan peneduh saat siang terik, air minum bersih, serta pemeliharaan dalam kelompok sosial agar tidak stres.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('rusa_tutul',))

        riwayat_konservasi_list = [
            ('rusa_tutul', 1, '1996', 'Lower Risk / Least Concern', 'Risiko Rendah'),
            ('rusa_tutul', 2, '2008', 'Least Concern', 'Risiko Rendah'),
            ('rusa_tutul', 3, '2015', 'Least Concern', 'Risiko Rendah'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('rusa_tutul',))

        referensi_list = [
            (
                'rusa_tutul', 'Status Konservasi IUCN',
                'Duckworth, J. W., Kumar, N. S., Anwarul Islam, M., Sagar Baral, H., & Timmins, R.', 2015,
                'Axis axis',
                'The IUCN Red List of Threatened Species',
                '2015', None, 'e.T41783A22158006',
                '10.2305/IUCN.UK.2015-4.RLTS.T41783A22158006.en',
                'https://doi.org/10.2305/IUCN.UK.2015-4.RLTS.T41783A22158006.en',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'rusa_tutul', 'Biologi, Morfologi & Ekologi Spesies',
                'Randel, C. J., et al.', 2021,
                'Axis axis (Artiodactyla: Cervidae)',
                'Mammalian Species',
                '53', '1004', '51-64',
                '10.1093/mspecies/seab006',
                'https://doi.org/10.1093/mspecies/seab006',
                'Jurnal Ilmiah Peer-Reviewed',
                'ciri_fisik, habitat_persebaran, pola_hidup, perilaku_karakter, reproduksi_siklus',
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
        print("Data Rusa Tutul (rusa_tutul) dan 2 referensi ilmiah berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Rusa Tutul: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_rusa_tutul()