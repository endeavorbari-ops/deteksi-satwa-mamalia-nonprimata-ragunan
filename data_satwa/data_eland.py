# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_eland():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'eland',
            'Eland',
            'Common Eland',
            'Tragelaphus oryx',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Artiodactyla | Famili: Bovidae | Genus: Tragelaphus | Spesies: Tragelaphus oryx',

            # 6-9: 4 Data ringkasan
            'Padang savana, hutan terbuka, dataran semak belukar, hingga pegunungan di Afrika bagian timur dan selatan.',
            'Herbivora pemakan daun, pucuk semak, rumput, umbi, serta buah-buahan savana.',
            'Least Concern (LC) — Risiko Rendah (IUCN Red List)',
            'Salah satu antelop terbesar di dunia bertubuh gagah mirip sapi, berbulu cokelat pasir dengan garis putih samar di sisi tubuh, gelambir lebar di leher, dan tanduk lurus berulir spiral.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Eland adalah salah satu spesies antelop terbesar dan terberat di dunia. '
                'Tinggi bahu pejantan dewasa mencapai 1,5–1,8 meter dengan berat 500–900 kg, sedangkan betina lebih ramping dengan berat sekitar 300–600 kg. '
                'Bulunya pendek berwarna cokelat kekuningan pasir (pada jantan tua cenderung berubah keabu-abuan kebiruan) dengan beberapa garis vertikal putih tipis di sisi tubuh. '
                'Baik jantan maupun betina memiliki tanduk kokoh yang berulir spiral rapi, serta lipatan kulit lebar yang menggantung di bawah leher (gelambir/dewlap) yang sangat mencolok pada pejantan.'
            ),
            # 11. habitat_persebaran
            (
                'Eland berasal dari wilayah Afrika bagian timur dan selatan—termasuk Kenya, Tanzania, Namibia, Botswana, Zimbabwe, hingga Afrika Selatan. '
                'Mereka sangat adaptif dan mampu hidup di savana kering, hutan semak terbuka, padang rumput, hingga lereng pegunungan tinggi, selama tersedia pepohonan atau semak pakan.'
            ),
            # 12. pola_hidup
            (
                'Eland adalah satwa nomaden yang hidup dalam kawanan dinamis berjumlah puluhan hingga ratusan ekor di alam liar, terutama kelompok betina dan anak-anaknya, sementara pejantan tua lebih sering menyendiri atau membentuk kelompok jantan kecil. '
                'Mereka aktif terutama pada pagi dan sore hari untuk makan, serta mampu menempuh jarak sangat jauh mengikuti musim hujan dan ketersediaan tumbuhan.'
            ),
            # 13. perilaku_karakter
            (
                'Meski berbadan sebesar sapi besar, Eland ternyata sangat lincah dan memiliki kemampuan melompat yang luar biasa: dari posisi berdiri diam, mereka sanggup melompati pagar setinggi lebih dari 2 meter. '
                'Sifatnya relatif tenang, tidak terlalu teritorial, dan saat menghadapi bahaya, induk betina kerap membentuk barisan untuk melindungi anak-anaknya.'
            ),
            # 14. komunikasi_sosial
            (
                "Salah satu cara komunikasi unik pada Eland jantan adalah bunyi 'klik-klik' keras yang terdengar dari sendi lututnya saat berjalan—penelitian menunjukkan suara ini menjadi sinyal ukuran tubuh dan kekuatan pejantan kepada rivalnya tanpa harus berkelahi. "
                'Mereka juga berkomunikasi lewat dengusan, lenguhan, dan kontak bau.'
            ),
            # 15. makanan_strategi
            (
                'Eland adalah herbivora campuran yang lebih banyak memakan daun pohon, pucuk semak, ranting muda, dan buah (browser), tetapi juga memakan rumput hijau muda saat musim hujan. '
                'Dengan tanduk spiralnya yang kokoh, Eland sering menarik dan mematahkan cabang pohon yang agak tinggi agar daunnya mudah dijangkau, serta menggali umbi berair saat kemarau.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Eland sangat tangguh menghadapi iklim savana yang panas dan kering. '
                'Mereka dapat memperoleh sebagian besar kebutuhan air langsung dari daun dan umbi yang dimakan sehingga sanggup bertahan lama tanpa minum air permukaan. '
                'Selain itu, suhu tubuh Eland dapat sedikit meningkat pada siang hari yang terik agar menghemat pengeluaran cairan lewat keringat, lalu kembali sejuk di malam hari.'
            ),
            # 17. reproduksi_siklus
            (
                'Eland dapat berkembang biak sepanjang tahun dengan puncak kelahiran biasanya bertepatan dengan musim hujan saat pakan melimpah. '
                'Masa kehamilan berlangsung sekitar 9 bulan dan induk melahirkan satu ekor anak. '
                'Anak Eland disembunyikan di rumput tinggi selama beberapa hari pertama sebelum bergabung dengan kelompok anak-anak lain di dalam kawanan.'
            ),
            # 18. predator_ancaman
            (
                'Di Afrika, predator alaminya adalah singa, hiena tutul, anjing liar Afrika, dan macan tutul (terutama mengincar anak Eland). '
                'Ancaman dari manusia meliputi perburuan untuk daging, pemasangan pagar peternakan yang menghalangi migrasi, serta hilangnya padang savana akibat perluasan pemukiman.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Eland (Tragelaphus oryx) dalam kategori Risiko Rendah atau Least Concern (LC). '
                'Meski populasinya menyusut di luar kawasan lindung, keberadaannya tetap terjaga dengan baik di berbagai taman nasional Afrika dan peternakan konservasi satwa liar.'
            ),
            # 20. peran_ekosistem
            (
                'Sebagai herbivora besar pemakan semak dan daun, Eland membantu menjaga keseimbangan antara pepohonan semak dan padang rumput savana serta menyebarkan biji tumbuhan melalui pergerakan migrasinya yang luas.'
            ),
            # 21. fakta_unik
            (
                '• Pelompat ulung bertubuh raksasa: Meski beratnya bisa melebihi 800 kg, Eland mampu melompati rintangan setinggi lebih dari 2 hingga 2,5 meter.\n'
                "• Lutut yang berbunyi 'klik': Saat Eland jantan dewasa melangkah, lututnya mengeluarkan bunyi klik keras yang memberi tahu lawan seberapa besar dan tangguh dirinya.\n"
                '• Tahan haus di savana: Eland mampu bertahan lama tanpa minum air sungai karena pandai menyerap air dari daun dan umbi.\n'
                '• Sama-sama bertanduk spiral: Berbeda dari banyak antelop lain, baik Eland jantan maupun betina sama-sama memiliki tanduk spiral panjang.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Karena terbiasa hidup berkelompok dan aktif menjelajah di padang terbuka, Eland di kebun binatang membutuhkan kandang yang sangat luas dengan pagar yang cukup tinggi dan aman, tempat berteduh dari terik matahari, teman kelompok sosial, serta kombinasi pakan hijauan rumput dan dedaunan ranting.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('eland',))

        riwayat_konservasi_list = [
            ('eland', 1, '1996', 'Lower Risk / Conservation Dependent', 'Risiko Rendah'),
            ('eland', 2, '2008', 'Least Concern', 'Risiko Rendah'),
            ('eland', 3, '2016', 'Least Concern', 'Risiko Rendah'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('eland',))

        referensi_list = [
            (
                'eland', 'Status Konservasi IUCN',
                'IUCN Red List of Threatened Species', None,
                'Tragelaphus oryx (Common Eland)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'eland', 'Taksonomi Mamalia',
                'Mammal Diversity Database (ASM)', 2025,
                'Tragelaphus oryx (Pallas, 1766)',
                'American Society of Mammalogists',
                None, None, None,
                None,
                'https://www.mammaldiversity.org/',
                'Basis Data Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah',
                '2026-11-20'
            ),
            (
                'eland', 'Observasi Lapangan Koleksi',
                'Taman Margasatwa Ragunan', 2026,
                'Observasi Koleksi Satwa Mamalia Non Primata (Eland)',
                'Dokumentasi Lapangan Taman Margasatwa Ragunan',
                None, None, None,
                None,
                None,
                'Institusi Konservasi Lokal (Observasi Lapangan)',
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
        print("Data Eland (eland) dan 3 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Eland: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_eland()
