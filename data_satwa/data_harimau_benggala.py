# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_harimau_benggala():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'harimau_bengala',
            'Harimau Bengala',
            'Bengal Tiger',
            'Panthera tigris tigris',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Carnivora | Famili: Felidae | Genus: Panthera | Spesies: Panthera tigris (Subspesies: Panthera tigris tigris)',

            # 6-9: 4 Data ringkasan
            'Hutan tropis, hutan gugur kering, padang rumput tinggi, hingga hutan bakau Sundarbans di India, Nepal, Bhutan, dan Bangladesh.',
            'Karnivora puncak pemangsa rusa (seperti chital dan sambar), babi hutan, kerbau liar, serta mamalia sedang hingga besar.',
            'Endangered (EN) — Terancam Punah (IUCN Red List)',
            'Kucing besar berbadan sangat kekar dengan bulu oranye cerah bergaris loreng hitam tegas, perut putih, dan ukuran jauh lebih besar dibandingkan Harimau Sumatera.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Harimau Bengala termasuk salah satu kucing besar terbesar di dunia. Panjang total jantan dewasa (termasuk ekor) berkisar 2,7–3,1 meter dengan berat 180–260 kg, '
                'sedangkan betina lebih kecil dengan berat sekitar 100–160 kg. '
                'Bulunya berwarna kuning keoranyean cerah hingga kemerahan dengan garis loreng hitam yang berjarak lebih renggang dibandingkan Harimau Sumatera, serta warna putih pada bagian perut, dagu, dan bagian dalam kaki. '
                'Terdapat pula varian warna genetik langka berupa harimau putih berbelang gelap (bukan albino, melainkan mutasi genetik resesif).'
            ),
            # 11. habitat_persebaran
            (
                'Harimau Bengala merupakan populasi harimau liar terbanyak di dunia, tersebar terutama di India serta sebagian wilayah Nepal, Bhutan, dan Bangladesh. '
                'Mereka mampu menempati beragam tipe habitat, mulai dari hutan hujan tropis, hutan gugur kering, padang rumput tinggi di kaki Pegunungan Himalaya, hingga ekosistem hutan bakau pasang surut di Sundarbans.'
            ),
            # 12. pola_hidup
            (
                'Harimau Bengala adalah satwa teritorial yang hidup menyendiri (soliter), kecuali induk betina yang sedang membesarkan anak-anaknya. '
                'Wilayah jelajah seekor jantan biasanya luas dan dapat tumpang tindih dengan wilayah beberapa betina, namun dijaga ketat dari jantan lain. '
                'Mereka paling aktif berburu sejak senja hingga fajar (krepuskular dan nokturnal) untuk memanfaatkan keremangan cahaya.'
            ),
            # 13. perilaku_karakter
            (
                'Berbeda dari kebanyakan kucing yang menghindari air, Harimau Bengala adalah perenang handal dan gemar berendam di sungai atau kolam untuk menyejukkan tubuh di cuaca panas. '
                'Saat berburu, mereka mengandalkan kesabaran—mengendap sangat dekat di balik semak sebelum menyergap mangsa dengan kecepatan ledak jarak pendek.'
            ),
            # 14. komunikasi_sosial
            (
                'Harimau Bengala menandai batas wilayahnya menggunakan semprotan urine, kotoran, serta bekas cakaran di batang pohon untuk mencegah perkelahian langsung yang berisiko fatal. '
                'Mereka berkomunikasi lewat auman keras yang terdengar dari jarak beberapa kilometer, geraman peringatan, hingga suara dengusan lembut ("chuffing") sebagai sapaan ramah antara induk dan anak atau saat kawin.'
            ),
            # 15. makanan_strategi
            (
                'Sebagai karnivora sejati dan predator puncak, Harimau Bengala memburu mangsa berkuku berukuran sedang hingga besar seperti rusa tutul (chital), rusa sambar, babi hutan, nilgai, hingga gaur muda. '
                'Mereka melumpuhkan mangsa melalui gigitan kuat pada leher atau tenggorokan, lalu menyeret hasil buruannya ke tempat tersembunyi untuk dimakan selama beberapa hari.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Pola belang vertikal pada tubuhnya memecah siluet badan di antara rumput tinggi dan bayangan pepohonan sehingga sangat efektif untuk kamuflase saat mengendap. '
                'Penglihatan malamnya jauh lebih tajam dibandingkan manusia, kuku tajamnya dapat ditarik masuk agar tetap runcing, dan struktur tubuhnya yang berotot kuat memungkinkannya menaklukkan mangsa lebih berat dari dirinya sendiri.'
            ),
            # 17. reproduksi_siklus
            (
                'Harimau betina mencapai dewasa kelamin sekitar usia 3–4 tahun, sedangkan jantan sekitar 4–5 tahun. '
                'Masa kehamilan berlangsung sekitar 100–105 hari dan induk melahirkan 2 hingga 4 ekor anak di sarang yang tersembunyi. '
                'Induk mengasuh dan melatih anaknya berburu selama sekitar 1,5–2 tahun sebelum mereka pergi mencari wilayah masing-masing.'
            ),
            # 18. predator_ancaman
            (
                'Sebagai predator puncak, Harimau Bengala dewasa tidak memiliki predator alami. '
                'Ancaman utamanya berasal dari ulah manusia, meliputi hilangnya serta terpecahnya habitat hutan akibat pertumbuhan penduduk, berkurangnya satwa mangsa, konflik dengan peternak, serta perburuan liar untuk perdagangan kulit, tulang, dan bagian tubuh lainnya.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Harimau (Panthera tigris) beserta populasi Harimau Bengala dalam kategori Terancam Punah atau Endangered (EN). '
                'Berkat program perlindungan intensif dan pengelolaan cagar harimau di India dan Nepal, populasi Harimau Bengala menjadi bagian terbesar dari harimau liar yang tersisa di dunia saat ini.'
            ),
            # 20. peran_ekosistem
            (
                'Sebagai predator puncak, Harimau Bengala menjaga keseimbangan ekosistem dengan mengendalikan populasi satwa herbivora seperti rusa dan babi hutan. '
                'Dengan terkendalinya jumlah herbivora, vegetasi hutan dan padang rumput tidak habis dimakan secara berlebihan sehingga seluruh ekosistem tetap sehat.'
            ),
            # 21. fakta_unik
            (
                '• Pola loreng seperti sidik jari: Tidak ada dua harimau yang memiliki pola belang identik, bahkan pola garisnya tercetak hingga ke kulit di bawah bulu.\n'
                '• Bercak putih di belakang telinga: Bintik putih mencolok di belakang telinga membantu anak harimau mengikuti induknya di semak gelap.\n'
                '• Perenang ulung: Harimau Bengala di kawasan hutan bakau Sundarbans terbiasa berenang melintasi sungai lebar.\n'
                '• Sapaan ramah tanpa mendengkur: Harimau tidak mendengkur seperti kucing rumah, melainkan mengeluarkan bunyi semburan lembut dari hidung ("chuffing") saat merasa ramah.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Di lingkungan kebun binatang, Harimau Bengala memerlukan kandang luas yang teduh dengan kolam air untuk berenang dan mendinginkan tubuh, batang kayu untuk mencakar, tempat pengamatan tinggi, jadwal pakan daging terukur, serta pengayaan aroma atau mainan berburu agar tetap aktif dan terhindar dari perilaku stres berulang.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('harimau_bengala',))

        riwayat_konservasi_list = [
            ('harimau_bengala', 1, '1986', 'Endangered', 'Terancam Kepunahan'),
            ('harimau_bengala', 2, '1996', 'Endangered', 'Terancam Kepunahan'),
            ('harimau_bengala', 3, '2008', 'Endangered', 'Terancam Kepunahan'),
            ('harimau_bengala', 4, '2010', 'Endangered', 'Terancam Kepunahan'),
            ('harimau_bengala', 5, '2021', 'Endangered', 'Terancam Kepunahan'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('harimau_bengala',))

        referensi_list = [
            (
                'harimau_bengala', 'Status Konservasi IUCN',
                'IUCN Red List of Threatened Species', None,
                'Panthera tigris (Tiger)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'harimau_bengala', 'Daftar Koleksi & Taksonomi Lokal',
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
            (
                'harimau_bengala', 'Taksonomi Mamalia',
                'Mammal Diversity Database (ASM)', 2025,
                'Panthera tigris (Linnaeus, 1758)',
                'American Society of Mammalogists',
                None, None, None,
                None,
                'https://www.mammaldiversity.org/',
                'Basis Data Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah',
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
        print("Data Harimau Bengala (harimau_bengala) dan referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Harimau Bengala: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_harimau_benggala()