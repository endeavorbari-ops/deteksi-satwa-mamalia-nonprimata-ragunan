# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_banteng():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'banteng',
            'Banteng',
            'Banteng',
            'Bos javanicus',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Artiodactyla | Famili: Bovidae | Genus: Bos | Spesies: Bos javanicus',

            # 6-9: 4 Data ringkasan
            'Hutan hujan tropis dataran rendah, hutan sekunder, dan padang rumput terbuka di Jawa, Kalimantan, serta daratan Asia Tenggara.',
            'Herbivora pemakan rumput, daun, tunas, buah-buahan, serta palem hutan saat musim kemarau.',
            'Critically Endangered (CR) — Kritis (IUCN Red List, asesmen 2024 / amandemen 2025)',
            'Sapi liar gagah dengan bercak putih mencolok di bokong dan kaki bawah seperti memakai kaus kaki putih; jantan Jawa berwarna hitam, betina cokelat kemerahan.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Banteng adalah sapi liar bertubuh besar dan berotot. '
                'Tinggi pundaknya dapat mencapai sekitar 1,6 meter dengan panjang tubuh sekitar 2,3 meter. '
                'Banteng jantan umumnya memiliki berat 680–810 kg dan individu yang sangat besar bisa mendekati 1 ton, sedangkan betina bertubuh lebih ringan. '
                'Perbedaan jantan dan betina sangat jelas: banteng jantan Jawa berwarna cokelat gelap hingga hitam legam dengan tanduk melengkung ke atas, sementara betina dan anak berwarna cokelat kemerahan. '
                'Baik jantan maupun betina punya ciri khas berupa bercak putih lebar di bokong serta keempat kaki bawah berwarna putih.'
            ),
            # 11. habitat_persebaran
            (
                'Banteng tersebar terpisah-pisah di Asia Tenggara (seperti Kamboja, Thailand, Myanmar, dan Laos) serta Indonesia, khususnya di Pulau Jawa dan Kalimantan. '
                'Di Jawa bagian barat daya seperti Taman Nasional Ujung Kulon, banteng sangat menyukai hutan hujan tropis dataran rendah, hutan sekunder, dan padang penggembalaan terbuka. '
                'Satwa ini cenderung memilih bagian inti hutan yang tenang dan jauh dari gangguan aktivitas manusia.'
            ),
            # 12. pola_hidup
            (
                'Penelitian kamera jebak di hutan tropis Indonesia menunjukkan bahwa banteng aktif baik pada siang maupun malam hari sepanjang tahun. '
                'Banteng betina dan anak-anaknya umumnya hidup berkelompok dalam kawanan, sementara pejantan dewasa bisa hidup menyendiri atau membentuk kelompok kecil di luar musim kawin.'
            ),
            # 13. perilaku_karakter
            (
                'Banteng adalah satwa yang sangat waspada terhadap bahaya. '
                'Di alam liar, mereka cenderung menghindari wilayah tepi hutan yang ramai manusia serta sangat peka terhadap keberadaan predator seperti ajag (anjing hutan Asia) dengan memilih area merumput yang aman.'
            ),
            # 14. komunikasi_sosial
            (
                'Sebagai satwa yang hidup dalam kawanan, banteng menjaga kekompakan kelompok melalui pengamatan visual, bau, dan sinyal suara saat berpindah lokasi maupun ketika mendeteksi ancaman di sekitar padang rumput.'
            ),
            # 15. makanan_strategi
            (
                'Banteng adalah herbivora pemamah biak yang utamanya memakan rumput, dedaunan, semak, dan buah-buahan hutan. '
                'Ketika padang rumput mengering di musim kemarau, banteng cerdik mencari pakan alternatif seperti tumbuhan palem hutan langkap (Arenga obtusifolia) agar tetap mendapatkan asupan nutrisi.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Kemampuan beraktivitas secara fleksibel baik siang maupun malam hari membantu banteng menyesuaikan diri terhadap panas cuaca maupun gangguan di sekitarnya. '
                'Kebiasaan beralih ke tumbuhan palem hutan saat kemarau juga menjadi kunci bertahannya banteng di hutan tropis dataran rendah.'
            ),
            # 17. reproduksi_siklus
            (
                'Pada setiap siklus kelahiran, induk banteng umumnya melahirkan satu ekor anak setelah masa kebuntingan sekitar 9–10 bulan. '
                'Anak banteng terlahir berwarna cokelat kemerahan dan selalu berada di dekat induk serta kawanan betina untuk mendapatkan perlindungan.'
            ),
            # 18. predator_ancaman
            (
                'Di hutan Jawa, predator alami banteng adalah ajag atau anjing hutan Asia (Cuon alpinus). '
                'Namun, penyebab utama penurunan populasi banteng secara drastis adalah aktivitas manusia, mulai dari perburuan dan pemasangan jerat di hutan, menyusutnya habitat, hingga persaingan pakan dan risiko penularan penyakit dari sapi ternak domestik.'
            ),
            # 19. status_konservasi
            (
                'Pada pembaruan terbaru IUCN Red List (asesmen 2024, amandemen 2025), status banteng resmi meningkat dari Terancam Punah menjadi Kritis atau Critically Endangered (CR) dengan tren populasi yang terus menurun. '
                'Di Indonesia, banteng merupakan satwa yang dilindungi undang-undang dan menjadi prioritas perlindungan di taman nasional serta program pelepasliaran kembali di Asia Tenggara.'
            ),
            # 20. peran_ekosistem
            (
                'Sebagai herbivora berukuran besar, aktivitas merumput banteng membantu menjaga keseimbangan tumbuhan bawah dan padang rumput di hutan sekunder, sekaligus menjadi bagian penting rantai makanan bagi predator alami.'
            ),
            # 21. fakta_unik
            (
                '• Statusnya baru naik menjadi Kritis (CR): IUCN menaikkan tingkat ancaman banteng pada 2024/2025 karena populasinya menyusut cepat di Asia Tenggara.\n'
                '• Aktif siang dan malam: Di hutan Ujung Kulon, banteng tidak hanya keluar siang hari, melainkan tetap aktif hingga malam hari.\n'
                '• Punya menu darurat saat kemarau: Ketika rumput sulit ditemukan, banteng memakan tumbuhan palem hutan langkap untuk bertahan hidup.\n'
                "• Tanda 'kaus kaki putih': Bercak putih di bokong dan keempat kaki bawah memudahkan anggota kawanan saling mengenali di kerimbunan hutan."
            ),
            # 22. kesejahteraan_satwa
            (
                'Untuk menjaga kesehatan fisik dan mentalnya, banteng membutuhkan area gerak yang luas dengan kombinasi lahan terbuka dan tempat teduh, lingkungan yang tenang dari gangguan berlebih, pasokan pakan hijauan beragam, serta pemisahan yang aman dari ternak domestik agar terhindar dari penularan penyakit.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('banteng',))

        riwayat_konservasi_list = [
            ('banteng', 1, '1986', 'Vulnerable', 'Rentan'),
            ('banteng', 2, '1988', 'Vulnerable', 'Rentan'),
            ('banteng', 3, '1990', 'Vulnerable', 'Rentan'),
            ('banteng', 4, '1994', 'Vulnerable', 'Rentan'),
            ('banteng', 5, '1996', 'Endangered', 'Terancam Kepunahan'),
            ('banteng', 6, '2000', 'Endangered', 'Terancam Kepunahan'),
            ('banteng', 7, '2008', 'Endangered', 'Terancam Kepunahan'),
            ('banteng', 8, '2016', 'Endangered', 'Terancam Kepunahan'),
            ('banteng', 9, '2024', 'Critically Endangered', 'Sangat Terancam Kepunahan (amandemen 2025)'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('banteng',))

        referensi_list = [
            (
                'banteng', 'Status Konservasi IUCN',
                'Groenenberg, M., & Gray, T. N. E.', 2025,
                'Bos javanicus (amended version of 2024 assessment)',
                'The IUCN Red List of Threatened Species',
                '2025', None, 'e.T2888A270543638',
                '10.2305/IUCN.UK.2025-1.RLTS.T2888A270543638.en',
                'https://doi.org/10.2305/IUCN.UK.2025-1.RLTS.T2888A270543638.en',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'habitat_persebaran, predator_ancaman, status_konservasi, ringkasan_status, fakta_unik',
                '2026-11-20'
            ),
            (
                'banteng', 'Ekologi, Pola Aktivitas & Pakan',
                'Rahman, D. A., Herliansyah, R., et al.', 2019,
                'Ecology and Conservation of the Endangered Banteng (Bos javanicus) in Indonesia Tropical Lowland Forest',
                'HAYATI Journal of Biosciences',
                '26', '2', '68-80',
                '10.4308/hjb.26.2.68',
                'https://doi.org/10.4308/hjb.26.2.68',
                'Jurnal Ilmiah Peer-Reviewed',
                'habitat_persebaran, pola_hidup, perilaku_karakter, makanan_strategi, kemampuan_adaptasi, predator_ancaman, peran_ekosistem, fakta_unik, kesejahteraan_satwa',
                '2026-11-20'
            ),
            (
                'banteng', 'Relung Ekologi & Persebaran Jawa',
                'Rahman, D. A.', 2020,
                'Ecological niche and potential distribution of the endangered Bos javanicus in south-western Java, Indonesia',
                'THERYA',
                '11', '1', '57-68',
                '10.12933/therya-20-840',
                'https://doi.org/10.12933/therya-20-840',
                'Jurnal Ilmiah Peer-Reviewed',
                'habitat_persebaran, status_konservasi',
                '2026-11-20'
            ),
            (
                'banteng', 'Preferensi Habitat & Gangguan Manusia',
                'Chaiyarat, R., Ingudomnukul, P., Yimphrai, N., Nakbun, S., & Youngpoy, N.', 2023,
                'The Preferred Habitat of Reintroduced Banteng (Bos javanicus) at the Core and the Edge of Salakphra Wildlife Sanctuary, Thailand',
                'Animals',
                '13', '14', '2293',
                '10.3390/ani13142293',
                'https://doi.org/10.3390/ani13142293',
                'Jurnal Ilmiah Peer-Reviewed',
                'habitat_persebaran, perilaku_karakter, status_konservasi, kesejahteraan_satwa',
                '2026-11-20'
            ),
            (
                'banteng', 'Observasi Papan Informasi Lapangan',
                'Taman Margasatwa Ragunan', 2026,
                'Papan Informasi Kandang Banteng (Bos javanicus)',
                'Dokumentasi Lapangan Taman Margasatwa Ragunan',
                None, None, None,
                None,
                None,
                'Institusi Konservasi Lokal (Observasi Lapangan)',
                'ciri_fisik',
                '2026-10-15'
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
        print("Data Banteng (banteng) dan 5 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Banteng: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_banteng()
