# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_kangguru_pohon():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'kangguru_pohon',
            'Kanguru Pohon',
            'Grizzled Tree-kangaroo',
            'Dendrolagus inustus',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Diprotodontia | Famili: Macropodidae | Genus: Dendrolagus | Spesies: Dendrolagus inustus',

            # 6-9: 4 Data ringkasan
            'Tajuk pepohonan hutan hujan tropis dataran rendah hingga pegunungan di Papua bagian utara dan barat (termasuk Pulau Yapen dan Waigeo), Indonesia.',
            'Herbivora pemakan dedaunan pohon, pucuk muda, tumbuhan merambat, bunga, kulit kayu, dan buah-buahan hutan.',
            'Vulnerable (VU) — Rentan (IUCN Red List)',
            'Kanguru pemanjat pohon berbulu cokelat keabu-abuan gelap, telinga pendek membulat, kaki depan kekar bercakar melengkung tajam, serta ekor sangat panjang dan lebat yang menjuntai ke bawah.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Kanguru Pohon Kelabu (Dendrolagus inustus) adalah mamalia berkantung unik yang berevolusi untuk hidup di atas pepohonan. '
                'Panjang tubuhnya berkisar 60–80 cm dengan ekor silindris sangat panjang dan lebat mencapai 60–85 cm, serta berat dewasa sekitar 8–17 kg. '
                'Berbeda dari kanguru tanah, kaki depannya hampir sama kuat dengan kaki belakangnya, telapak kakinya lebar berbantalan kasar anti-selip, cakarnya panjang melengkung untuk mencengkeram kulit kayu, telinganya lebih pendek membulat, dan bulunya berwarna cokelat keabu-abuan gelap dengan warna lebih terang di bagian perut.'
            ),
            # 11. habitat_persebaran
            (
                'Satwa endemik kawasan Papua ini tersebar di hutan hujan tropis pesisir utara dan barat Pulau Papua (termasuk Semenanjung Kepala Burung, Pegunungan Foja, serta pulau-pulau sekitarnya seperti Yapen, Waigeo, dan Misool) hingga Papua Nugini bagian utara. '
                'Mereka menghuni tajuk hutan primer dan pegunungan bervegetasi rapat dari dataran rendah hingga ketinggian sekitar 1.400 meter.'
            ),
            # 12. pola_hidup
            (
                'Kanguru Pohon menghabiskan sebagian besar waktunya di atas cabang pepohonan tinggi (arboreal) dan hanya sesekali turun ke tanah untuk berpindah pohon atau mencari pakan tertentu. '
                'Mereka cenderung hidup menyendiri (soliter), kecuali induk bersama anaknya, dan aktif mencari makan terutama pada senja, malam, hingga pagi hari.'
            ),
            # 13. perilaku_karakter
            (
                'Meski tampak agak canggung dan lamban saat berjalan di tanah, Kanguru Pohon sangat cekatan di atas pohon. '
                'Mereka memanjat batang pohon dengan memeluk batang menggunakan lengan kuat dan mendorong naik dengan kaki belakang, serta sanggup melompat jauh antar-dahan—bahkan melompat turun dari ketinggian belasan meter ke tanah tanpa cedera.'
            ),
            # 14. komunikasi_sosial
            (
                'Kanguru Pohon tergolong pendiam di tajuk hutan; interaksi sosial utamanya terjadi antara induk dan anak serta saat musim kawin melalui suara pelan, sentuhan, dan penandaan aroma di dahan wilayahnya.'
            ),
            # 15. makanan_strategi
            (
                'Sebagai herbivora pemakan daun tajuk (folivora), menu utamanya berupa aneka daun pohon hutan, pucuk muda, tanaman epifit, pakis, bunga, buah hutan, serta sesekali kulit kayu. '
                'Kedua tangan depannya yang kuat digunakan untuk menarik cabang dan memegang daun saat makan sambil bertengger di dahan.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Ekornya yang luar biasa panjang dan berat bukan untuk melilit dahan, melainkan berfungsi sebagai bandul penyeimbang (counterbalance) saat meniti cabang tinggi. '
                'Telapak kaki yang lebar bertekstur seperti karet dan cakar melengkung kuat mencegahnya tergelincir di batang pohon hujan yang licin. '
                'Arah tumbuh rambut di punggungnya pun mengarah ke depan agar air hujan mudah mengalir jatuh saat ia duduk membungkuk di dahan.'
            ),
            # 17. reproduksi_siklus
            (
                'Seperti marsupial lain, Kanguru Pohon memiliki masa kehamilan singkat (sekitar 40–45 hari) dan melahirkan satu ekor bayi yang sangat mungil. '
                'Bayi langsung merangkak masuk ke kantung induk dan tinggal di dalamnya selama sekitar 9–10 bulan hingga tubuhnya cukup besar dan kuat untuk memanjat cabang pohon sendiri.'
            ),
            # 18. predator_ancaman
            (
                'Predator alaminya di Papua antara lain ular sanca besar dan elang Papua. '
                'Ancaman utama yang terus menggerus populasinya adalah perburuan liar untuk diambil daging dan bulunya, perdagangan satwa ilegal, serta pembukaan hutan untuk penebangan kayu, perkebunan, dan infrastruktur jalan.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Kanguru Pohon Kelabu (Dendrolagus inustus) dalam kategori Rentan atau Vulnerable (VU) dengan tren populasi menurun. '
                'Di Indonesia, seluruh jenis kanguru pohon Papua dilindungi secara ketat oleh peraturan perundang-undangan nasional.'
            ),
            # 20. peran_ekosistem
            (
                'Sebagai pemakan daun dan buah di lapisan kanopi hutan hujan Papua, Kanguru Pohon membantu menjaga keseimbangan pertumbuhan tajuk pepohonan serta membantu penyebaran biji tumbuhan hutan.'
            ),
            # 21. fakta_unik
            (
                '• Kanguru yang jago memanjat pohon: Meski berkerabat dengan kanguru Australia di padang rumput, Kanguru Pohon berevolusi kembali hidup di tajuk hutan hujan Papua.\n'
                '• Jas hujan alami dari bulu: Bulu di bagian punggungnya tumbuh terbalik ke arah kepala sehingga air hujan langsung tergelincir jatuh saat ia tidur membungkuk.\n'
                '• Tahan jatuh dari ketinggian: Kanguru Pohon dilaporkan mampu melompat dari dahan setinggi lebih dari 15 meter ke lantai hutan tanpa terluka.\n'
                '• Bisa menggerakkan kaki belakang bergantian: Tidak seperti kanguru tanah yang selalu melompat dengan kedua kaki bersamaan, Kanguru Pohon bisa melangkahkan kaki belakangnya secara bergantian saat memanjat dahan.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Sebagai penghuni tajuk pohon, Kanguru Pohon di kebun binatang sangat memerlukan kandang tinggi yang dilengkapi banyak cabang pohon kokoh, jembatan kayu, rak bertengger di ketinggian, suhu yang teduh, serta pakan daun-daunan segar dan buah yang diletakkan di tempat tinggi.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('kangguru_pohon',))

        riwayat_konservasi_list = [
            ('kangguru_pohon', 1, '1994', 'Vulnerable', 'Rentan'),
            ('kangguru_pohon', 2, '1996', 'Data Deficient', 'Kekurangan Data'),
            ('kangguru_pohon', 3, '2008', 'Vulnerable', 'Rentan'),
            ('kangguru_pohon', 4, '2016', 'Vulnerable', 'Rentan'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('kangguru_pohon',))

        referensi_list = [
            (
                'kangguru_pohon', 'Status Konservasi IUCN',
                'IUCN Red List of Threatened Species', None,
                'Dendrolagus inustus (Grizzled Tree-kangaroo)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'kangguru_pohon', 'Taksonomi Mamalia',
                'Mammal Diversity Database (ASM)', 2025,
                'Dendrolagus inustus Müller, 1840',
                'American Society of Mammalogists',
                None, None, None,
                None,
                'https://www.mammaldiversity.org/',
                'Basis Data Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah',
                '2026-11-20'
            ),
            (
                'kangguru_pohon', 'Daftar Koleksi & Verifikasi Visual',
                'Taman Margasatwa Ragunan', 2025,
                'Data Satwa Mamalia Non Primata per Desember 2025 (No. 20 Kanguru Pohon)',
                'Taman Margasatwa Ragunan',
                None, None, None,
                None,
                'https://ragunanzoo.jakarta.go.id/info-pengunjung/data-satwa/',
                'Institusi Konservasi Lokal',
                'identitas, nama_ilmiah, ciri_fisik',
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
        print("Data Kanguru Pohon (kangguru_pohon) dan 3 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Kanguru Pohon: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_kangguru_pohon()
