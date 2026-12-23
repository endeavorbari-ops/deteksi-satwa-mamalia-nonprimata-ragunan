# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_kangguru_papua():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'kangguru_papua',
            'Kanguru Papua (Kanguru Walabi)',
            'Dusky Pademelon',
            'Thylogale brunii',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Diprotodontia | Famili: Macropodidae | Genus: Thylogale | Spesies: Thylogale brunii',

            # 6-9: 4 Data ringkasan
            'Hutan hujan tropis dataran rendah, tepi hutan, dan savana bersemak di bagian selatan Papua serta Kepulauan Aru, Indonesia.',
            'Herbivora pemakan daun, rumput, pucuk semak, tunas muda, dan buah-buahan hutan.',
            'Vulnerable (VU) — Rentan (IUCN Red List)',
            'Kanguru darat khas Papua bertubuh gempal berukuran sedang berbulu cokelat gelap keabu-abuan dengan perut lebih terang, moncong gelap, dan garis pucat samar di pipi serta pinggul.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Kanguru Papua atau Kanguru Walabi—secara ilmiah dikenal sebagai Pelandu Aru atau Dusky Pademelon (Thylogale brunii)—adalah marsupial (mamalia berkantung) darat berukuran sedang asli wilayah Papua. '
                'Secara taksonomi, satwa ini termasuk genus Thylogale dan berbeda dari Kanguru Pohon (genus Dendrolagus) maupun Kanguru Tanah berukuran lebih besar (Notamacropus agilis). '
                'Tubuhnya tampak kompak dan gempal dengan panjang kepala dan tubuh sekitar 45–65 cm, ekor 35–55 cm, serta berat dewasa sekitar 3–10 kg (pejantan lebih besar dan berotot dibandingkan betina). '
                'Bulunya pendek lembut berwarna cokelat tua hingga cokelat keabu-abuan gelap di punggung, lebih pucat di bagian perut, dengan garis pucat samar di pipi dan sisi pinggul.'
            ),
            # 11. habitat_persebaran
            (
                'Satwa ini asli dari Pulau Papua bagian selatan (Indonesia dan Papua Nugini) serta Kepulauan Aru dan Kepulauan Kai. '
                'Mereka menghuni lantai hutan hujan tropis dataran rendah, hutan galeri di tepi sungai, hutan sekunder, hingga kawasan peralihan antara hutan dan padang rumput savana.'
            ),
            # 12. pola_hidup
            (
                'Kanguru Papua adalah satwa darat (terestrial) yang paling aktif mencari makan pada waktu senja, malam hari, hingga dini hari (krepuskular dan nokturnal). '
                'Pada siang hari yang panas, mereka beristirahat di balik semak belukar lebat. '
                'Di alam liar mereka cenderung hidup menyendiri atau membentuk kelompok longgar kecil di area makan yang kaya pakan.'
            ),
            # 13. perilaku_karakter
            (
                'Satwa ini bersifat pemalu, tenang, dan lincah. '
                'Saat makan, mereka duduk bertumpu pada kaki belakang dan ekor sambil memegang potongan makanan menggunakan kedua tangan depannya yang cekatan. '
                'Bila terkejut, mereka dapat melompat cepat menerobos semak rendah untuk mencari perlindungan.'
            ),
            # 14. komunikasi_sosial
            (
                'Kanguru Papua berkomunikasi melalui suara dengusan pendek, decakan pelan antara induk dan anak, serta hentakan kaki belakang ke tanah sebagai tanda peringatan ketika merasakan ancaman di sekitarnya.'
            ),
            # 15. makanan_strategi
            (
                'Sebagai herbivora marsupial, makanannya meliputi aneka dedaunan, pucuk semak, rumput lunak, umbi, dan buah-buahan yang jatuh di lantai hutan. '
                'Saat fajar dan senja, mereka keluar ke tepi hutan terbuka untuk merumput lalu segera kembali ke keteduhan semak hutan.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Tubuhnya yang kompak dan kaki belakang yang kuat dirancang bukan untuk lompatan jarak jauh di padang terbuka luas, melainkan untuk bergerak lincah dan bermanuver cepat di dalam semak hutan tropis Papua. '
                'Warna bulunya yang cokelat gelap sangat efektif menyamarkannya di lantai hutan yang teduh.'
            ),
            # 17. reproduksi_siklus
            (
                'Seperti marsupial lainnya, betina memiliki kantung (marsupium) di bagian perut untuk membesarkan anaknya. '
                'Setelah masa kehamilan singkat (sekitar satu bulan), bayi lahir sangat mungil lalu merangkak masuk ke kantung induk untuk menyusu dan tumbuh selama sekitar 6–7 bulan sebelum mulai keluar menjelajah.'
            ),
            # 18. predator_ancaman
            (
                'Predator alaminya di Papua antara lain ular sanca besar, elang Papua, serta anjing liar. '
                'Ancaman terbesarnya berasal dari perburuan liar secara intensif untuk diambil dagingnya serta penyempitan habitat akibat pembukaan hutan dan perluasan permukiman.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Kanguru Papua / Pelandu Aru (Thylogale brunii) dalam status Rentan atau Vulnerable (VU) dengan tren populasi terus menurun. '
                'Di Indonesia, satwa berkantung khas Papua ini termasuk satwa yang dilindungi secara hukum berdasarkan Peraturan Menteri LHK No. P.106 Tahun 2018.'
            ),
            # 20. peran_ekosistem
            (
                'Sebagai herbivora penghuni lantai hutan di Papua, Kanguru Papua membantu menjaga keragaman tumbuhan bawah dan turut menyebarkan biji tumbuhan hutan.'
            ),
            # 21. fakta_unik
            (
                '• Anggota famili kanguru pertama yang dicatat sains Eropa: Spesies ini pertama kali dideskripsikan secara ilmiah oleh Schreber (1778) dari catatan Cornelis de Bruijn atas spesimen asal Kepulauan Aru yang dipelihara di Batavia (Jakarta).\n'
                '• Beda genus dengan Kanguru Pohon dan Kanguru Tanah: Meskipun sama-sama berasal dari Papua, Kanguru Papua (Thylogale brunii) hidup di lantai hutan, bukan pemanjat pohon seperti genus Dendrolagus (Kanguru Pohon), dan bertubuh lebih kecil serta lebih gelap daripada Kanguru Tanah (Notamacropus agilis).\n'
                '• Suka memegang makanan dengan tangan: Saat makan buah atau sayuran, mereka duduk santai dan menggenggam pakan memakai kedua kaki depannya.\n'
                '• Kanguru asli Indonesia: Keberadaan spesies ini menunjukkan bahwa mamalia berkantung khas famili Macropodidae juga hidup alami di wilayah timur Indonesia.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Di kebun binatang, Kanguru Papua membutuhkan kandang luas bertanah alami yang rimbun dengan banyak pepohonan peneduh dan semak persembunyian, akses air minum bersih, pakan dedaunan segar, sayuran, dan buah seimbang, serta suasana yang tenang agar tidak mudah panik.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('kangguru_papua',))

        riwayat_konservasi_list = [
            ('kangguru_papua', 1, '1982', 'Vulnerable', 'Rentan'),
            ('kangguru_papua', 2, '1994', 'Vulnerable', 'Rentan'),
            ('kangguru_papua', 3, '1996', 'Vulnerable', 'Rentan'),
            ('kangguru_papua', 4, '2008', 'Vulnerable', 'Rentan'),
            ('kangguru_papua', 5, '2016', 'Vulnerable', 'Rentan'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('kangguru_papua',))

        referensi_list = [
            (
                'kangguru_papua', 'Taksonomi & Sistematika Marsupial',
                'Jackson, S., & Groves, C.', 2015,
                'Taxonomy of Australian Mammals',
                'CSIRO Publishing',
                None, None, None,
                None,
                'https://www.publish.csiro.au/book/7228/',
                'Buku Referensi Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah, ciri_fisik, fakta_unik',
                '2026-12-23'
            ),
            (
                'kangguru_papua', 'Ekologi & Persebaran Mamalia Papua',
                'Flannery, T. F.', 1995,
                'Mammals of New Guinea (Revised and Updated Edition)',
                'Cornell University Press / Reed Books',
                None, None, None,
                None,
                None,
                'Buku Monografi Ilmiah',
                'ciri_fisik, habitat_persebaran, pola_hidup, fakta_unik',
                '2026-12-23'
            ),
            (
                'kangguru_papua', 'Status Konservasi IUCN',
                'IUCN Red List of Threatened Species', 2016,
                'Thylogale brunii (Dusky Pademelon)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, predator_ancaman, riwayat_konservasi',
                '2026-12-23'
            ),
            (
                'kangguru_papua', 'Taksonomi Mamalia Terkini',
                'Mammal Diversity Database (ASM)', 2025,
                'Thylogale brunii (Schreber, 1778)',
                'American Society of Mammalogists',
                None, None, None,
                None,
                'https://www.mammaldiversity.org/',
                'Basis Data Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah',
                '2026-12-23'
            ),
            (
                'kangguru_papua', 'Daftar Koleksi & Verifikasi Visual',
                'Taman Margasatwa Ragunan', 2025,
                'Data Satwa Mamalia Non Primata per Desember 2025 (No. 22 Kanguru Walabi)',
                'Taman Margasatwa Ragunan',
                None, None, None,
                None,
                'https://ragunanzoo.jakarta.go.id/info-pengunjung/data-satwa/',
                'Institusi Konservasi Lokal',
                'identitas, nama_ilmiah, ciri_fisik',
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
        print("Data Kanguru Papua (kangguru_papua) dan 5 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Kanguru Papua: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_kangguru_papua()
