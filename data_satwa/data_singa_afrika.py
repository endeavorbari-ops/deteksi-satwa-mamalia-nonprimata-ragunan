# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_singa_afrika():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'singa_afrika',
            'Singa Afrika',
            'African Lion (Masai Lion)',
            'Panthera leo massaicus',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Carnivora | Famili: Felidae | Genus: Panthera | Spesies: Panthera leo (Subspesies tradisional: P. l. massaicus / kelompok P. l. melanochaita)',

            # 6-9: 4 Data ringkasan
            'Padang savana, padang rumput terbuka, dan hutan semak di Afrika Sub-Sahara (terutama Afrika Timur untuk populasi Masai).',
            'Karnivora puncak pemburu berkelompok yang memangsa zebra, wildebeest, antelop, kerbau Afrika, dan satwa besar savana.',
            'Vulnerable (VU) — Rentan pada tingkat spesies Panthera leo (IUCN Red List, 2023)',
            'Satu-satunya kucing besar yang hidup berkelompok (pride) dengan perbedaan jantan-betina sangat mencolok: jantan bersurai lebat di kepala dan leher, sedangkan betina tidak bersurai.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Singa Afrika adalah kucing besar terbesar kedua di dunia setelah harimau dan satu-satunya kucing yang menampilkan perbedaan penampilan jantan dan betina secara sangat jelas. '
                'Singa jantan dewasa memiliki rambut surai tebal mengelilingi kepala dan lehernya dengan berat sekitar 150–250 kg, sedangkan betina bertubuh lebih ramping tanpa surai dengan berat 110–180 kg. '
                'Bulunya pendek berwarna kuning kecokelatan pasir (cokelat keemasan) yang menyatu dengan rumput savana kering, dan ujung ekornya dilengkapi jumbai rambut hitam khas.'
            ),
            # 11. habitat_persebaran
            (
                'Singa Afrika hidup di berbagai negara Afrika Sub-Sahara, terutama di Afrika Timur (seperti Tanzania dan Kenya bagi populasi Singa Masai) serta Afrika Selatan. '
                'Mereka menghuni padang rumput savana, dataran terbuka, dan hutan semak kering tempat banyak kawanan herbivora mencari makan, dari dataran rendah hingga ketinggian lebih dari 4.000 meter.'
            ),
            # 12. pola_hidup
            (
                'Berbeda dari harimau dan macan tutul yang penyendiri, singa adalah satu-satunya kucing besar yang hidup dalam kelompok sosial permanen bernama pride. '
                'Satu pride biasanya terdiri atas beberapa betina yang masih berkerabat (rata-rata 4–6 ekor, bisa hingga belasan), anak-anak mereka, serta koalisi 1–4 pejantan dewasa. '
                'Singa beristirahat dan tidur hingga 16–20 jam sehari demi menghemat energi, lalu aktif berburu pada malam hari atau saat fajar dan senja.'
            ),
            # 13. perilaku_karakter
            (
                'Di dalam pride terdapat pembagian tugas alami: singa betina yang lebih lincah menjadi pemburu utama secara berkelompok dan merawat anak bersama-sama, sementara pejantan bertugas berpatroli menjaga wilayah kekuasaan dari koalisi pejantan asing dan hiena. '
                'Penelitian jangka panjang di Serengeti membuktikan kelompok pride yang lebih besar lebih unggul dalam mempertahankan wilayah berkualitas terbaik.'
            ),
            # 14. komunikasi_sosial
            (
                'Singa sangat aktif membangun keakraban kelompok lewat sentuhan—seperti saling menggosokkan kepala, menjilati bulu, dan tidur berdekatan. '
                'Auman singa adalah yang paling keras di antara seluruh keluarga kucing, sanggup terdengar hingga jarak sekitar 8 kilometer di padang savana untuk menegaskan batas wilayah dan memanggil anggota kelompok yang terpisah.'
            ),
            # 15. makanan_strategi
            (
                'Sebagai karnivora puncak, mangsa utamanya meliputi zebra, wildebeest, impala, kerbau Afrika, hingga jerapah. '
                'Singa betina menerapkan strategi berburu kooperatif: sebagian mengepung dan menggiring mangsa menuju rekan yang bersembunyi di semak, lalu melumpuhkannya secara cepat. '
                'Singa juga tidak ragu merebut hasil buruan predator lain seperti hiena atau citah.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Warna bulu kuning pasir memudahkan singa bersembunyi di padang rumput kering saat mengintai mangsa. '
                'Surai tebal pada pejantan tidak hanya menjadi tanda kesehatan dan kekuatan untuk menarik betina, tetapi juga berfungsi melindungi leher dari gigitan lawan saat bertarung. '
                'Hidup berkelompok memungkinkan singa menaklukkan mangsa jauh lebih besar dibandingkan kucing penyendiri.'
            ),
            # 17. reproduksi_siklus
            (
                'Singa dapat berkembang biak sepanjang tahun. Masa kehamilan berlangsung sekitar 105–110 hari (3,5 bulan) dan induk melahirkan 2 hingga 4 ekor anak di semak yang aman. '
                'Betina dalam satu pride sering melahirkan hampir bersamaan sehingga mereka dapat saling menyusui dan menjaga anak-anaknya secara bersama-sama.'
            ),
            # 18. predator_ancaman
            (
                'Singa dewasa adalah predator puncak tanpa pemangsa alami, meski kadang bersaing sengit dengan kawanan hiena tutul. '
                'Ancaman terbesar yang menyusutkan wilayah hidup singa hingga tersisa sebagian kecil dari sejarahnya berasal dari manusia: hilangnya habitat dan mangsa alami, konflik dengan peternak (balas dendam akibat ternak dimangsa), terjerat perangkap pemburu, serta perdagangan ilegal bagian tubuh singa.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List terbaru (2023) menetapkan Singa (Panthera leo) berstatus Rentan atau Vulnerable (VU) dengan tren populasi global menurun dan estimasi sekitar 20.000–25.000 individu dewasa dan sub-dewasa di alam liar. '
                'Populasi Afrika Timur dan Selatan (yang secara taksonomi modern dikelompokkan dalam Panthera leo melanochaita) menjadi tumpuan utama konservasi melalui taman nasional dan mitigasi konflik masyarakat.'
            ),
            # 20. peran_ekosistem
            (
                'Sebagai predator puncak di savana Afrika, singa menjaga keseimbangan populasi herbivora besar agar padang rumput tidak rusak akibat penggembalaan berlebih, sekaligus menyisakan bangkai mangsa yang memberi makan satwa pemakan bangkai seperti burung hering dan jakal.'
            ),
            # 21. fakta_unik
            (
                '• Auman terdengar 8 km: Suara auman singa dewasa dapat merambat hingga sekitar 8 kilometer melintasi dataran terbuka savana.\n'
                '• Satu-satunya kucing berkelompok: Di antara hampir 40 spesies kucing di dunia, hanya singa yang hidup dalam struktur sosial permanen (pride).\n'
                '• Betina adalah tulang punggung perburuan: Sebagian besar perburuan harian dilakukan oleh para singa betina secara terkoordinasi.\n'
                '• Surai gelap tanda pejantan tangguh: Surai yang lebih gelap dan lebat umumnya menandakan kadar hormon testosteron tinggi, nutrisi baik, serta lebih disukai betina.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Karena bersifat sangat sosial, singa di kebun binatang membutuhkan pemeliharaan dalam pasangan atau kelompok yang harmonis, kandang luas dengan tempat berteduh dan platform pengamatan tinggi, jadwal pakan daging terukur (termasuk hari puasa ringan seperti pola makan alaminya), serta pengayaan aroma dan benda cakar agar tetap aktif.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('singa_afrika',))

        riwayat_konservasi_list = [
            ('singa_afrika', 1, '1996', 'Vulnerable', 'Rentan'),
            ('singa_afrika', 2, '2002', 'Vulnerable', 'Rentan'),
            ('singa_afrika', 3, '2004', 'Vulnerable', 'Rentan'),
            ('singa_afrika', 4, '2008', 'Vulnerable', 'Rentan'),
            ('singa_afrika', 5, '2015', 'Vulnerable', 'Rentan'),
            ('singa_afrika', 6, '2016', 'Vulnerable', 'Rentan'),
            ('singa_afrika', 7, '2023', 'Vulnerable', 'Rentan'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('singa_afrika',))

        referensi_list = [
            (
                'singa_afrika', 'Status Konservasi IUCN',
                'Nicholson, S. K., et al.', 2023,
                'Panthera leo',
                'The IUCN Red List of Threatened Species',
                '2023', None, 'e.T15951A231696234',
                '10.2305/IUCN.UK.2023-1.RLTS.T15951A231696234.en',
                'https://doi.org/10.2305/IUCN.UK.2023-1.RLTS.T15951A231696234.en',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'singa_afrika', 'Struktur Sosial Pride & Teritorialitas',
                'Mosser, A., et al.', 2009,
                'Group territoriality and the benefits of sociality in the African Lion, Panthera leo',
                'Animal Behaviour',
                '78', '2', '359-370',
                '10.1016/j.anbehav.2009.04.024',
                'https://doi.org/10.1016/j.anbehav.2009.04.024',
                'Jurnal Ilmiah Peer-Reviewed',
                'pola_hidup, perilaku_karakter, fakta_unik',
                '2026-11-20'
            ),
            (
                'singa_afrika', 'Kohesi Sosial & Pengelolaan Ex-Situ',
                'Abell, J., Kirzinger, M. W. B., Gordon, Y., Kirk, J., Kokeŝ, R., Lynas, K., Mandinyenya, B., & Youldon, D.', 2013,
                'A Social Network Analysis of Social Cohesion in a Constructed Pride: Implications for Ex Situ Reintroduction of the African Lion (Panthera leo)',
                'PLoS ONE',
                '8', '12', 'e82541',
                '10.1371/journal.pone.0082541',
                'https://doi.org/10.1371/journal.pone.0082541',
                'Jurnal Ilmiah Peer-Reviewed',
                'komunikasi_sosial, kesejahteraan_satwa',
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
        print("Data Singa Afrika (singa_afrika) dan 3 referensi ilmiah berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Singa Afrika: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_singa_afrika()