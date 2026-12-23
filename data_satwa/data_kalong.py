# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_kalong():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'kalong',
            'Kalong',
            'Large Flying Fox',
            'Pteropus vampyrus',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Chiroptera | Famili: Pteropodidae | Genus: Pteropus | Spesies: Pteropus vampyrus',

            # 6-9: 4 Data ringkasan
            'Hutan bakau (mangrove), hutan hujan dataran rendah, pulau kecil, dan kebun buah di Asia Tenggara termasuk Indonesia.',
            'Pemakan nektar bunga, serbuk sari, dan buah-buahan matang (bukan pengisap darah).',
            'Endangered (EN) — Terancam Punah (IUCN Red List, 2022)',
            'Salah satu kelelawar terbesar di dunia dengan rentang sayap hingga 1,5 meter, wajah menyerupai rubah bermata besar, dan tanpa ekor.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Kalong besar (Pteropus vampyrus) adalah salah satu kelelawar terbesar di dunia. Rentang sayapnya dapat mencapai sekitar 1,5 meter, panjang tubuh 27–32 cm, dan berat badan antara 0,65–1,1 kg. '
                'Wajahnya menyerupai rubah dengan moncong memanjang, mata besar tajam, dan telinga meruncing, sehingga dijuluki "flying fox". '
                'Tubuhnya tidak berekor, berbulu cokelat gelap hingga kehitaman dengan bagian leher atau mantel berwarna cokelat kemerahan atau kekuningan yang umumnya lebih cerah pada jantan dewasa.'
            ),
            # 11. habitat_persebaran
            (
                'Kalong besar tersebar luas di Asia Tenggara, mencakup Indonesia (Sumatera, Jawa, Kalimantan, Bali, hingga Nusa Tenggara), Malaysia, Brunei, Thailand, Myanmar, Vietnam, dan Filipina. '
                'Pada siang hari mereka bertengger di pepohonan tinggi pada hutan bakau (mangrove), hutan primer dan sekunder, pulau-pulau kecil, maupun area dekat sumber buah.'
            ),
            # 12. pola_hidup
            (
                'Kalong adalah mamalia sosial yang tidur menggantung terbalik secara berkoloni di puncak pohon tinggi pada siang hari—satu koloni di alam liar dapat berisi ratusan hingga ribuan individu. '
                'Menjelang senja, mereka serentak terbang meninggalkan sarang (nokturnal) dan sanggup menempuh puluhan kilometer dalam semalam, bahkan bermigrasi lintas wilayah dan lintas negara untuk mencari pohon yang sedang berbunga atau berbuah.'
            ),
            # 13. perilaku_karakter
            (
                'Saat bertengger di siang hari, kalong sering terlihat membungkus tubuhnya dengan sayap atau mengibaskan sayap seperti kipas untuk menurunkan suhu tubuh di cuaca panas. '
                'Di lokasi makan yang ramai, mereka cukup riuh dan aktif menjaga cabang buah atau bunga dari perebutan individu lain dengan membentangkan sayap dan bersuara keras.'
            ),
            # 14. komunikasi_sosial
            (
                'Koloni kalong sangat komunikatif dengan beragam teriakan, pekikan, dan geraman saat berebut tempat bertengger, kawin, atau berinteraksi antara induk dan anak. '
                'Mereka juga memanfaatkan bau dari kelenjar aroma di bagian bahu serta gerakan membentangkan sayap sebagai sinyal wilayah.'
            ),
            # 15. makanan_strategi
            (
                'Meskipun nama ilmiahnya mengandung kata "vampyrus", kalong sama sekali tidak mengisap darah. Mereka murni pemakan tumbuhan: utamanya nektar dan bunga (seperti bunga durian dan kelapa) serta buah-buahan matang seperti ara (Ficus), mangga, rambutan, langsat, dan pisang. '
                'Kalong mengunyah daging buah untuk menelan sarinya lalu memuntahkan ampas berseratnya.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Berbeda dari kelelawar pemakan serangga yang mengandalkan ekolokasi suara, kalong memiliki penglihatan malam yang sangat tajam dan indra penciuman peka untuk menemukan bunga serta buah matang di kegelapan. '
                'Tendon khusus pada cakar kakinya otomatis mengunci saat menggantung terbalik, sehingga kalong bisa tidur nyenyak tanpa mengeluarkan tenaga dan tidak jatuh.'
            ),
            # 17. reproduksi_siklus
            (
                'Laju reproduksi kalong relatif lambat. Induk betina umumnya hanya melahirkan satu ekor anak dalam setahun setelah masa kehamilan sekitar 5–6 bulan. '
                'Pada minggu-minggu awal, bayi kalong terus menempel di dada induknya bahkan saat terbang mencari makan, sebelum akhirnya dititipkan di pohon sarang hingga mampu terbang mandiri.'
            ),
            # 18. predator_ancaman
            (
                'Predator alaminya meliputi burung pemangsa besar dan ular pohon, namun ancaman paling mematikan datang dari manusia. '
                'Perburuan besar-besaran untuk konsumsi daging dan obat tradisional, konflik dengan pemilik kebun buah, serta penebangan hutan bakau dan pohon sarang menyebabkan koloni kalong menghilang cepat di banyak wilayah Asia Tenggara.'
            ),
            # 19. status_konservasi
            (
                'Pada pembaruan IUCN Red List tahun 2022, status Kalong Besar meningkat menjadi Terancam Punah atau Endangered (EN) dengan tren populasi terus menurun (sebelumnya Near Threatened pada 2008). '
                'Karena sifatnya yang bermigrasi lintas batas wilayah, upaya konservasi memerlukan perlindungan pohon sarang mangrove, pengendalian perburuan, dan kerja sama regional.'
            ),
            # 20. peran_ekosistem
            (
                'Kalong adalah spesies kunci bagi hutan tropis dan perkebunan. Mereka merupakan penyerbuk utama bagi banyak pohon penting—termasuk durian dan petai—serta penyebar biji jarak jauh yang membantu menghijaukan kembali lahan hutan yang rusak.'
            ),
            # 21. fakta_unik
            (
                '• Berjasa besar bagi pecinta durian: Tanpa penyerbukan alami oleh kalong dan kelelawar buah saat mengisap nektar bunga durian di malam hari, produksi buah durian akan merosot tajam.\n'
                '• Tidak memakai sonar: Kalong tidak menggunakan ekolokasi, melainkan mata besar tajam dan hidung peka.\n'
                '• Penjelajah lintas negara: Pelacakan satelit membuktikan kalong mampu terbang bermigrasi melintasi perbatasan negara di Asia Tenggara (misalnya antara Malaysia, Indonesia, dan Thailand).\n'
                '• Namanya menipu: Kata "vampyrus" hanya merujuk pada ukurannya yang besar, padahal makanannya 100% buah dan nektar.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Di kebun binatang, kalong memerlukan kandang terbang (aviary) yang cukup tinggi dan luas agar bisa merentangkan sayap dan terbang, banyak tempat bergantung teduh dari panas matahari langsung, hidup dalam kelompok sosialnya, serta pakan buah-buahan segar beragam yang digantung di ketinggian.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('kalong',))

        riwayat_konservasi_list = [
            ('kalong', 1, '1996', 'Lower Risk / Least Concern', 'Risiko Rendah'),
            ('kalong', 2, '2008', 'Near Threatened', 'Hampir Terancam'),
            ('kalong', 3, '2022', 'Endangered', 'Terancam Kepunahan'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('kalong',))

        referensi_list = [
            (
                'kalong', 'Status Konservasi IUCN',
                'Mildenstein, T., Abdul Aziz, S., Paguntalan, L., Jakosalem, P. G., Mohd-Azlan, J., Tagtag, A., Bansa, L., Reintar, A. R., Struebig, M., Fredriksson, G., Lee, B., Thong, V. D., & Sheherazade', 2022,
                'Pteropus vampyrus',
                'The IUCN Red List of Threatened Species',
                '2022', None, 'e.T18766A22088824',
                '10.2305/IUCN.UK.2022-2.RLTS.T18766A22088824.en',
                'https://doi.org/10.2305/IUCN.UK.2022-2.RLTS.T18766A22088824.en',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'kalong', 'Pergerakan Migrasi & Ancaman Perburuan',
                'Epstein, J. H., Olival, K. J., & Pulliam, J. R. C.', 2009,
                'Pteropus vampyrus, a hunted migratory species with a multinational home-range and a need for regional management',
                'Journal of Applied Ecology',
                '46', '5', '991-1002',
                '10.1111/j.1365-2664.2009.01699.x',
                'https://doi.org/10.1111/j.1365-2664.2009.01699.x',
                'Jurnal Ilmiah Peer-Reviewed',
                'pola_hidup, predator_ancaman, status_konservasi, fakta_unik',
                '2026-11-20'
            ),
            (
                'kalong', 'Ancaman Perburuan di Kalimantan',
                'Struebig, M. J., Harrison, M. E., Cheyne, S. M., & Limin, S. H.', 2007,
                'Intensive Hunting of large Flying Foxes Pteropus vampyrus natunae in Central Kalimantan, Indonesian Borneo',
                'Oryx',
                '41', '3', '390-393',
                '10.1017/S0030605307000310',
                'https://doi.org/10.1017/S0030605307000310',
                'Jurnal Ilmiah Peer-Reviewed',
                'predator_ancaman, status_konservasi',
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
        print("Data Kalong (kalong) dan 3 referensi ilmiah berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Kalong: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_kalong()