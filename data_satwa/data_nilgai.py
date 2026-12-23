# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_nilgai():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'nilgai',
            'Nilgai',
            'Nilgai (Blue Bull)',
            'Boselaphus tragocamelus',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Artiodactyla | Famili: Bovidae | Genus: Boselaphus | Spesies: Boselaphus tragocamelus',

            # 6-9: 4 Data ringkasan
            'Hutan gugur kering, padang semak berduri, padang rumput terbuka, dan tepi lahan pertanian di India, Nepal, dan Pakistan.',
            'Herbivora pemakan rumput, daun semak, pucuk pohon, bunga, dan buah.',
            'Least Concern (LC) — Risiko Rendah (IUCN Red List)',
            'Antelop terbesar di Asia dengan pundak lebih tinggi daripada pinggul, bercak putih di tenggorokan dan pipi; pejantan berwarna abu-abu kebiruan bertanduk pendek, sedangkan betina cokelat kekuningan tanpa tanduk.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Nilgai adalah spesies antelop terbesar di benua Asia. '
                'Tinggi bahunya berkisar 1,2–1,5 meter dengan postur tubuh khas mirip kuda yang melandai ke belakang karena kaki depannya sedikit lebih panjang daripada kaki belakang. '
                "Perbedaan jantan dan betina sangat mencolok: pejantan dewasa memiliki berat 180–280 kg, berwarna abu-abu gelap kebiruan (sehingga dijuluki 'blue bull'), berjambul rambut leher menggantung, dan memiliki sepasang tanduk kerucut pendek tajam sepanjang 15–25 cm. "
                'Sementara itu, betina dan anak berwarna cokelat muda kekuningan, bertubuh lebih ringan (100–200 kg), dan tidak bertanduk. '
                'Keduanya memiliki corak putih khas di tenggorokan, pipi, serta di atas kuku kaki.'
            ),
            # 11. habitat_persebaran
            (
                'Nilgai berasal dari Anak Benua India—terutama tersebar luas di India bagian utara dan tengah serta dataran rendah Nepal dan Pakistan timur. '
                'Mereka menyukai lahan kering terbuka, hutan semak berduri, padang rumput, serta area tepi ladang, dan cenderung menghindari hutan hujan yang terlalu lebat maupun gurun pasir gersang.'
            ),
            # 12. pola_hidup
            (
                'Nilgai aktif pada siang hari (diurnal), terutama pagi dan sore hari untuk merumput, lalu berteduh di bawah pohon saat siang terik. '
                'Betina dan anak-anaknya hidup dalam kelompok kecil berisi 4–10 ekor, sedangkan pejantan dewasa hidup menyendiri atau membentuk kelompok bujangan terpisah di luar musim kawin.'
            ),
            # 13. perilaku_karakter
            (
                'Nilgai adalah pelari jarak jauh yang tangguh dan waspada, mampu berlari hingga kecepatan hampir 50 km/jam untuk menghindar dari bahaya. '
                'Saat pejantan bersaing memperebutkan wilayah atau pasangan, mereka saling mendorong dengan leher dan menjatuhkan diri pada lutut kaki depan untuk beradu tanduk.'
            ),
            # 14. komunikasi_sosial
            (
                'Nilgai termasuk satwa yang relatif pendiam, namun saat terkejut atau melihat predator mereka mengeluarkan suara dengusan pendek mirip batuk keras sebagai tanda bahaya. '
                'Pejantan menandai wilayahnya secara unik dengan terus-menerus membuang kotoran di satu titik tumpukan yang sama (latrine) hingga membentuk gundukan penanda bau.'
            ),
            # 15. makanan_strategi
            (
                'Nilgai adalah herbivora yang sangat adaptif memakan campuran rumput, daun semak berduri, pucuk ranting, bunga, dan buah-buahan kering. '
                'Saat kemarau panjang di India, mereka dapat bertahan beberapa hari tanpa minum air dengan memanfaatkan kelembapan dari tumbuhan yang dimakannya.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Toleransi tinggi terhadap panas terik dan kelangkaan air menjadikan Nilgai sangat tangguh di dataran kering India. '
                'Kaki panjang berotot serta penglihatan dan pendengaran tajam membantunya melarikan diri cepat di padang semak terbuka.'
            ),
            # 17. reproduksi_siklus
            (
                'Nilgai dapat berkembang biak sepanjang tahun dengan puncak tertentu. '
                'Masa kehamilan berlangsung sekitar 8–9 bulan (sekitar 240–255 hari), dan uniknya di antara antelop besar, Nilgai sangat sering melahirkan anak kembar dua (sekitar separuh dari seluruh kelahiran), meski bisa juga melahirkan 1 ekor. '
                'Anak Nilgai disembunyikan di rumput tinggi selama minggu-minggu awal sebelum aktif mengikuti induknya.'
            ),
            # 18. predator_ancaman
            (
                'Di habitat aslinya, predator alami Nilgai meliputi Harimau Bengala, singa Asia, macan tutul, dan anjing hutan India (dhole). '
                'Meski secara umum populasinya melimpah di India karena turut dihormati masyarakat lokal, di beberapa daerah terjadi konflik dengan petani akibat Nilgai memakan tanaman ladang.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Nilgai (Boselaphus tragocamelus) dalam kategori Risiko Rendah atau Least Concern (LC) karena populasinya di India sangat besar dan stabil, bahkan meluas di beberapa wilayah.'
            ),
            # 20. peran_ekosistem
            (
                'Di ekosistem hutan gugur kering dan padang semak India, Nilgai membantu mengendalikan pertumbuhan semak dan rumput sekaligus menjadi salah satu mangsa berukuran besar yang penting bagi Harimau Bengala dan macan tutul.'
            ),
            # 21. fakta_unik
            (
                "• Antelop terbesar di Asia: Nama 'Nilgai' berasal dari bahasa Hindi yang berarti 'sapi biru', merujuk pada warna bulu abu-abu kebiruan pada pejantannya.\n"
                '• Sering melahirkan kembar: Tidak seperti kebanyakan antelop besar yang hanya punya satu anak, Nilgai sangat sering melahirkan dua anak kembar sekaligus.\n'
                "• Punya 'toilet umum' penanda wilayah: Pejantan Nilgai rutin buang kotoran di lokasi tumpukan yang sama untuk menandai batas kekuasaannya.\n"
                '• Postur melandai seperti kuda: Kaki depannya lebih panjang dari kaki belakang sehingga bahunya tampak tinggi dan gagah.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Di kebun binatang, Nilgai membutuhkan kandang padang terbuka yang luas dan kering untuk berlari bebas, tempat teduh dari terik matahari, pagar yang aman, serta campuran pakan rumput segar, jerami berkualitas, dan dedaunan.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('nilgai',))

        riwayat_konservasi_list = [
            ('nilgai', 1, '1996', 'Lower Risk / Conservation Dependent', 'Risiko Rendah'),
            ('nilgai', 2, '2008', 'Least Concern', 'Risiko Rendah'),
            ('nilgai', 3, '2016', 'Least Concern', 'Risiko Rendah'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('nilgai',))

        referensi_list = [
            (
                'nilgai', 'Status Konservasi IUCN',
                'IUCN Red List of Threatened Species', None,
                'Boselaphus tragocamelus (Nilgai)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'nilgai', 'Taksonomi Mamalia',
                'Mammal Diversity Database (ASM)', 2025,
                'Boselaphus tragocamelus (Pallas, 1766)',
                'American Society of Mammalogists',
                None, None, None,
                None,
                'https://www.mammaldiversity.org/',
                'Basis Data Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah',
                '2026-11-20'
            ),
            (
                'nilgai', 'Daftar Koleksi Lokal',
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
        print("Data Nilgai (nilgai) dan 3 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Nilgai: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_nilgai()
