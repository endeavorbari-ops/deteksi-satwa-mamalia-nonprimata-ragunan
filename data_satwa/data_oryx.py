# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_oryx():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'oryx',
            'Arabian Oryx',
            'Arabian Oryx (White Oryx)',
            'Oryx leucoryx',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Artiodactyla | Famili: Bovidae | Genus: Oryx | Spesies: Oryx leucoryx',

            # 6-9: 4 Data ringkasan
            'Gurun pasir, dataran kerikil gersang, dan stepa kering di Semenanjung Arab (Arab Saudi, Oman, Uni Emirat Arab, Yordania, dan sekitarnya).',
            'Herbivora gurun pemakan rumput gurun, tunas semak kering, herba, akar, umbi, serta buah liar gurun.',
            'Vulnerable (VU) — Rentan (IUCN Red List; pulih dari status Punah di Alam Liar)',
            'Antelop gurun berbulu putih terang dengan corak cokelat gelap pada wajah dan keempat tungkai, serta sepasang tanduk panjang lurus bercincin yang dimiliki jantan maupun betina.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Arabian Oryx (Oryx leucoryx) adalah anggota terkecil dalam genus Oryx namun tampil sangat mencolok dengan bulu berwarna putih terang hampir di seluruh tubuh untuk memantulkan panas matahari gurun. '
                'Tinggi bahunya berkisar 80–105 cm dengan berat tubuh sekitar 65–75 kg. '
                'Keempat kakinya berwarna cokelat gelap hingga kehitaman, disertai bercak gelap khas di jembatan hidung, pipi, dan bawah rahang serta jumbai hitam pada ujung ekor. '
                'Baik jantan maupun betina memiliki sepasang tanduk lurus ramping bercincin sepanjang 50–75 cm yang mengarah ke atas dan sedikit melengkung ke belakang.'
            ),
            # 11. habitat_persebaran
            (
                'Spesies ini endemik di kawasan gurun dan semi-gurun Semenanjung Arab, mencakup dataran kerikil, bukit pasir, dan wadi kering di Oman, Arab Saudi, Uni Emirat Arab, Yordania, Qatar, Bahrain, serta wilayah Negev. '
                'Setelah sempat punah di alam liar pada awal tahun 1970-an, Arabian Oryx berhasil dikembalikan ke berbagai kawasan konservasi gurun melalui program reintroduksi internasional.'
            ),
            # 12. pola_hidup
            (
                'Arabian Oryx bersifat nomaden dan mampu berjalan jauh menyusuri gurun untuk mengikuti lokasi turunnya hujan dan tumbuhnya rumput baru. '
                'Di alam liar, mereka umumnya hidup dalam kelompok beranggotakan sekitar 5 hingga 30 individu yang terdiri dari jantan, betina, dan anakan. '
                'Mereka paling aktif merumput pada pagi hari, sore, hingga malam yang sejuk, lalu menggali cekungan dangkal di pasir teduh bawah pohon akasia untuk beristirahat saat suhu siang mencapai puncak.'
            ),
            # 13. perilaku_karakter
            (
                'Satwa ini memiliki kepekaan tinggi terhadap perubahan cuaca dan mampu mendeteksi lokasi hujan gurun dari jarak puluhan kilometer. '
                'Saat merasa terpojok atau mempertahankan wilayah, Arabian Oryx menundukkan kepalanya untuk mengarahkan sepasang tanduk panjang tajamnya ke depan sebagai pertahanan yang sangat efektif.'
            ),
            # 14. komunikasi_sosial
            (
                'Dalam kelompok, hierarki sosial diatur melalui postur tubuh tegak menyamping, gerakan kepala, serta adu tanduk ringan antarindividu agar tidak menimbulkan cedera serius. '
                'Mereka juga mengeluarkan dengusan peringatan saat mendeteksi gangguan dan memanfaatkan penandaan bau kelenjar kaki serta kotoran di sepanjang jalur jelajah.'
            ),
            # 15. makanan_strategi
            (
                'Sebagai herbivora gurun yang sangat efisien, Arabian Oryx memakan berbagai jenis rumput kering (seperti Stipagrostis), tunas semak gurun, daun muda, bunga, serta menggali akar dan umbi berair menggunakan kuku depannya. '
                'Mereka lebih banyak makan pada dini hari dan malam hari saat kadar kelembapan serta embun pada tumbuhan berada pada titik tertinggi.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Arabian Oryx merupakan salah satu mamalia besar paling teradaptasi di lingkungan gurun ekstrem. '
                'Bulu putihnya memantulkan radiasi surya, kuku lebarnya mencegah tubuh terperosok di pasir lunak, dan sistem termoregulasi heterotermiknya memungkinkan suhu tubuh meningkat beberapa derajat di siang hari untuk menghemat air tanpa perlu berkeringat—bahkan mampu bertahan berminggu-minggu hingga berbulan-bulan tanpa minum air terbuka selama mendapat tumbuhan berair.'
            ),
            # 17. reproduksi_siklus
            (
                'Masa kehamilan berlangsung sekitar 8,5 bulan (240–260 hari) dan induk melahirkan satu ekor anak. '
                'Bayi Arabian Oryx lahir dengan bulu berwarna cokelat pasir polos sebagai kamuflase alami di gurun, lalu perlahan berubah menjadi putih cerah seiring pertumbuhan menjelang usia 3–6 bulan. '
                'Pada musim kemarau ekstrem, aktivitas reproduksi dapat menurun secara alami demi kelangsungan hidup induk.'
            ),
            # 18. predator_ancaman
            (
                'Di alam liar Semenanjung Arab, predator alaminya sangat terbatas (seperti serigala Arab bagi anakan yang rentan). '
                'Ancaman historis yang pernah memusnahkannya di alam liar adalah perburuan tak terkendali memakai kendaraan bermotor dan senjata api, hingga individu liar terakhir diperkirakan tertembak di Oman pada tahun 1972. '
                'Kini ancaman utamanya mencakup kekeringan berkepanjangan akibat perubahan iklim, perburuan ilegal lokal, dan fragmentasi padang rumput oleh pagar.'
            ),
            # 19. status_konservasi
            (
                'Arabian Oryx adalah salah satu kisah sukses konservasi paling terkenal di dunia. '
                'Setelah dinyatakan Punah di Alam Liar (Extinct in the Wild) pada awal 1970-an, program penangkaran internasional ("World Herd") dan reintroduksi sejak 1980-an berhasil memulihkan populasinya sehingga pada tahun 2011 IUCN Red List menurunkannya dari Endangered menjadi Vulnerable (Rentan)—menjadi spesies pertama dalam sejarah yang berhasil pulih dari status Punah di Alam Liar ke kategori Rentan. '
                'Spesies ini tetap tercantum pada Appendix I CITES dengan estimasi sekitar 1.220 individu liar dan 6.000–7.000 individu di penangkaran global.'
            ),
            # 20. peran_ekosistem
            (
                'Sebagai herbivora besar asli gurun Arab, Arabian Oryx berperan menjaga dinamika vegetasi rumput dan semak gurun, menyebarkan biji tumbuhan tahan kering lewat kotorannya, serta menjadi spesies payung (flagship species) bagi pelestarian ekosistem gurun.'
            ),
            # 21. fakta_unik
            (
                '• Diduga menginspirasi legenda Unicorn: Ketika dilihat tepat dari samping (profil), sepasang tanduk lurus panjang Arabian Oryx tampak menyatu seperti satu tanduk tunggal di dahi.\n'
                '• Kisah sukses konservasi bersejarah: Menjadi mamalia pertama di dunia yang status IUCN-nya berhasil pulih dari Punah di Alam Liar (EW) kembali ke Rentan (VU).\n'
                '• Mampu mencium hujan dari jauh: Kawanan oryx dapat bergerak puluhan kilometer menuju kawasan gurun yang baru turun hujan untuk menemukan tunas rumput segar.\n'
                '• Hemat air luar biasa: Mampu memenuhi hampir seluruh kebutuhan cairannya dari embun pagi dan kandungan air di dalam dedaunan serta umbi gurun.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Di kebun binatang beriklim tropis lembap, Arabian Oryx membutuhkan kandang terbuka kering dengan drainase baik dan alas pasir/tanah padat untuk menjaga kesehatan kuku, area berteduh dari hujan lebat, ruang gerak cukup luas agar tidak terjadi benturan tanduk, serta pakan jerami kering (hay), rumput berserat, dan mineral seimbang.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('oryx',))

        riwayat_konservasi_list = [
            ('oryx', 1, '1986', 'Endangered', 'Terancam Kepunahan'),
            ('oryx', 2, '1988', 'Endangered', 'Terancam Kepunahan'),
            ('oryx', 3, '1990', 'Endangered', 'Terancam Kepunahan'),
            ('oryx', 4, '1994', 'Endangered', 'Terancam Kepunahan'),
            ('oryx', 5, '1996', 'Endangered', 'Terancam Kepunahan'),
            ('oryx', 6, '2008', 'Endangered', 'Terancam Kepunahan'),
            ('oryx', 7, '2011', 'Vulnerable', 'Rentan'),
            ('oryx', 8, '2017', 'Vulnerable', 'Rentan'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('oryx',))

        referensi_list = [
            (
                'oryx', 'Status Konservasi IUCN Resmi',
                'IUCN SSC Antelope Specialist Group', 2017,
                'Oryx leucoryx',
                'The IUCN Red List of Threatened Species',
                '2017', None, 'e.T15569A50191626',
                '10.2305/IUCN.UK.2017-2.RLTS.T15569A50191626.en',
                'https://dx.doi.org/10.2305/IUCN.UK.2017-2.RLTS.T15569A50191626.en',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, predator_ancaman, habitat_persebaran, riwayat_konservasi',
                '2026-12-23'
            ),
            (
                'oryx', 'Konservasi & Reintroduksi Arabian Oryx',
                'Yahya, A. E., Othman, Y. A., Sawalhah, M. N., & Holechek, J. L.', 2022,
                'The potential of remotely-sensed data to identify suitable sites for the reintroduction of Arabian Oryx (Oryx leucoryx)',
                'Zoology in the Middle East',
                '68', '2', '109-120',
                None,
                'https://pmc.ncbi.nlm.nih.gov/articles/PMC10421546/',
                'Jurnal Ilmiah Internasional (Peer-Reviewed)',
                'habitat_persebaran, status_konservasi',
                '2026-12-23'
            ),
            (
                'oryx', 'Fisiologi & Kesehatan Arabian Oryx',
                'Vassart, M., & Greth, A.', 1991,
                'Hematological and serum chemistry values for Arabian oryx (Oryx leucoryx)',
                'Journal of Wildlife Diseases',
                '27', '3', '506-508',
                '10.7589/0090-3558-27.3.506',
                'https://doi.org/10.7589/0090-3558-27.3.506',
                'Jurnal Ilmiah Internasional (Peer-Reviewed)',
                'kemampuan_adaptasi, kesejahteraan_satwa',
                '2026-12-23'
            ),
            (
                'oryx', 'Daftar Koleksi Lokal',
                'Taman Margasatwa Ragunan', 2025,
                'Arabian Oryx (Oryx leucoryx)',
                'Taman Margasatwa Ragunan',
                None, None, None,
                None,
                'https://ragunanzoo.jakarta.go.id/satwa-ragunan/mamalia-id/arabian-oryx/',
                'Institusi Konservasi Lokal',
                'identitas, pola_hidup, nama_ilmiah',
                '2026-12-23'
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
        print("Data Arabian Oryx (oryx) dan 4 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Arabian Oryx: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_oryx()