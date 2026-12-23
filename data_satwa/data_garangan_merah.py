# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_garangan_merah():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'garangan_merah',
            'Garangan Merah',
            'Javan Mongoose (Small Asian Mongoose)',
            'Urva javanica',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Carnivora | Famili: Herpestidae | Genus: Urva | Spesies: Urva javanica (nama ilmiah sebelumnya: Herpestes javanicus)',

            # 6-9: 4 Data ringkasan
            'Semak belukar, tepi hutan, padang rumput, lahan pertanian, dan area sekitar sungai di Asia Tenggara termasuk Jawa dan Sumatera.',
            'Karnivora oportunis pemakan tikus, serangga, kadal, katak, ular, kepiting, telur, serta sesekali buah.',
            'Least Concern (LC) — Risiko Rendah (IUCN Red List)',
            'Karnivora mungil bertubuh panjang ramping dengan kaki pendek, moncong runcing, telinga kecil bulat, serta bulu cokelat kemerahan berbintik halus.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Garangan Merah atau Garangan Jawa (Urva javanica, sebelumnya diklasifikasikan sebagai Herpestes javanicus) adalah mamalia karnivora bertubuh ramping memanjang dengan kaki pendek dan ekor meruncing panjang. '
                'Panjang tubuhnya berkisar 30–40 cm dengan ekor sekitar 25–30 cm dan berat badan kurang dari 1 kg (sekitar 400–900 gram). '
                'Bulunya pendek, agak kasar, dan berwarna cokelat kemerahan hingga cokelat keabu-abuan dengan corak bintik halus seperti lada-garam, moncong lancip, serta daun telinga mungil yang membulat.'
            ),
            # 11. habitat_persebaran
            (
                'Habitat asli Garangan Jawa (Urva javanica) meliputi kawasan Asia Tenggara daratan (Thailand, Kamboja, Laos, Vietnam, Semenanjung Malaysia) hingga Indonesia di Pulau Jawa dan Sumatera—terpisah secara geografis dan genetik dari Garangan India Kecil (Urva auropunctata) di Asia Selatan. '
                'Satwa ini sangat mudah menyesuaikan diri sehingga dapat ditemukan di tepi hutan, semak belukar, padang rumput, perkebunan, hingga area dekat persawahan dan saluran air.'
            ),
            # 12. pola_hidup
            (
                'Garangan Merah adalah satwa terestrial (hidup di permukaan tanah) yang aktif terutama pada siang hari (diurnal). '
                'Mereka umumnya berburu dan menjelajah sendirian (soliter), meski terkadang terlihat berpasangan saat musim kawin atau induk bersama anak-anaknya. '
                'Untuk beristirahat, garangan menggali liang di tanah atau memanfaatkan celah akar pohon dan bebatuan.'
            ),
            # 13. perilaku_karakter
            (
                'Hewan ini terkenal luar biasa gesit, penuh rasa ingin tahu, dan pemberani. '
                'Saat mengawasi lingkungan di rumput tinggi, garangan sering berdiri tegak menggunakan kedua kaki belakangnya. '
                'Kecepatan refleksnya membuatnya sanggup menghindari patukan ular berbisa sambil melancarkan serangan balik yang cepat.'
            ),
            # 14. komunikasi_sosial
            (
                'Garangan berkomunikasi melalui tanda aroma dari kelenjar pipi dan pangkal ekor yang digosokkan ke batu atau ranting untuk menandai wilayah. '
                'Mereka juga menggunakan berbagai suara seperti geraman rendah, gonggongan pendek, hingga desisan tajam saat terkejut atau merasa terancam.'
            ),
            # 15. makanan_strategi
            (
                'Garangan Merah adalah pemburu oportunis yang memakan aneka serangga besar (belalang, kumbang), tikus, kadal, katak, kalajengking, burung kecil, telur, kepiting, hingga ular—dan sesekali melengkapinya dengan buah-buahan. '
                'Untuk memecah telur bercangkang keras, garangan punya cara unik: melemparkan telur ke belakang di antara kedua kaki belakangnya hingga membentur batu sampai pecah.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Tubuhnya yang ramping lentur memudahkan garangan masuk ke liang tikus dan celah semak rapat untuk mengejar mangsa. '
                'Garangan juga memiliki ketahanan parsial terhadap jenis bisa ular tertentu berkat struktur reseptor saraf khususnya, ditambah refleks gerakan yang sangat cepat sehingga jarang terkena patukan.'
            ),
            # 17. reproduksi_siklus
            (
                'Garangan dapat berkembang biak lebih dari sekali dalam setahun. '
                'Masa kehamilan berlangsung sekitar 7 minggu (sekitar 49 hari) dan induk melahirkan 2 hingga 4 ekor anak di dalam liang tanah yang aman. '
                'Induk merawat dan melatih anaknya berburu hingga mereka mandiri pada usia beberapa bulan.'
            ),
            # 18. predator_ancaman
            (
                'Di alam liar, garangan dapat dimangsa oleh burung elang, ular sanca besar, anjing liar, atau karnivora berukuran lebih besar. '
                'Karena kemampuannya beradaptasi dekat lahan pertanian, spesies ini relatif tangguh meski tetap menghadapi ancaman konflik dengan peternak unggas, tertabrak kendaraan, dan penangkapan lokal.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Garangan Jawa (Urva javanica, yang pada asesmen sebelumnya tercatat dengan nama lama Herpestes javanicus) dalam kategori Risiko Rendah atau Least Concern (LC) karena populasinya masih stabil, tersebar luas di Asia Tenggara, dan sangat adaptif di berbagai habitat alami maupun semi-alami.'
            ),
            # 20. peran_ekosistem
            (
                'Di ekosistem aslinya seperti Pulau Jawa dan Sumatera, garangan berperan penting sebagai pengendali alami populasi hama tikus, serangga besar, dan ular di sekitar tepi hutan maupun lahan pertanian.'
            ),
            # 21. fakta_unik
            (
                '• Pemburu ular yang pemberani: Berkat refleks kilat dan ketahanan khusus terhadap racun tertentu, garangan terkenal mampu melumpuhkan ular berbisa.\n'
                '• Cara unik memecah telur: Garangan memecahkan telur atau siput keras dengan melemparkannya ke belakang lewat sela kaki ke arah batu.\n'
                '• Suka berdiri tegak mengintip: Seperti meerkat yang masih satu keluarga dengannya, garangan kerap berdiri di dua kaki belakang untuk memantau bahaya.\n'
                '• Pembaruan taksonomi ilmiah (Herpestes javanicus → Urva javanica): Meskipun di literatur lama dan beberapa daftar koleksi lokal masih tertulis Herpestes javanicus, analisis filogenetik DNA oleh Patou et al. (2009) membuktikan kelompok garangan Asia memiliki garis evolusi terpisah dari genus Herpestes Afrika sehingga dipindahkan ke genus Urva dan diakui secara resmi oleh Mammal Diversity Database (ASM); studi Veron et al. (2007) juga memisahkannya sebagai spesies tersendiri dari Garangan India Kecil (Urva auropunctata).'
            ),
            # 22. kesejahteraan_satwa
            (
                'Karena aktif bergerak dan suka menggali pada siang hari, Garangan Merah di kebun binatang membutuhkan kandang beralas tanah dan pasir untuk menggali, banyak batu serta kayu tempat bersembunyi dan memanjat rendah, serta pengayaan pakan seperti serangga atau daging tersembunyi untuk menyalurkan naluri berburunya.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('garangan_merah',))

        riwayat_konservasi_list = [
            ('garangan_merah', 1, '1996', 'Lower Risk / Least Concern', 'Risiko Rendah'),
            ('garangan_merah', 2, '2008', 'Least Concern', 'Risiko Rendah'),
            ('garangan_merah', 3, '2016', 'Least Concern', 'Risiko Rendah'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('garangan_merah',))

        referensi_list = [
            (
                'garangan_merah', 'Revisi Taksonomi Genus (Herpestes → Urva)',
                'Patou, M.-L., McLenachan, P. A., Morley, C. G., Couloux, A., Jennings, A. P., & Veron, G.', 2009,
                'Molecular phylogeny of the Herpestidae (Mammalia, Carnivora) with a special emphasis on the Asian Herpestes',
                'Molecular Phylogenetics and Evolution',
                '53', '1', '69-80',
                '10.1016/j.ympev.2009.05.038',
                'https://doi.org/10.1016/j.ympev.2009.05.038',
                'Jurnal Ilmiah Internasional (Peer-Reviewed)',
                'klasifikasi_taksonomi, nama_ilmiah, fakta_unik',
                '2026-12-23'
            ),
            (
                'garangan_merah', 'Sistematika & Pemisahan Spesies',
                'Veron, G., Patou, M.-L., Pothet, G., Simberloff, D., & Jennings, A. P.', 2007,
                'Systematic status and biogeography of the Javan and small Indian mongooses (Herpestidae, Carnivora)',
                'Zoologica Scripta',
                '36', '1', '1-10',
                '10.1111/j.1463-6409.2006.00261.x',
                'https://doi.org/10.1111/j.1463-6409.2006.00261.x',
                'Jurnal Ilmiah Internasional (Peer-Reviewed)',
                'klasifikasi_taksonomi, habitat_persebaran, fakta_unik',
                '2026-12-23'
            ),
            (
                'garangan_merah', 'Taksonomi Mamalia Terkini',
                'Mammal Diversity Database (ASM)', 2025,
                'Urva javanica (É. Geoffroy Saint-Hilaire, 1818)',
                'American Society of Mammalogists',
                None, None, None,
                None,
                'https://www.mammaldiversity.org/',
                'Basis Data Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah, fakta_unik',
                '2026-12-23'
            ),
            (
                'garangan_merah', 'Status Konservasi IUCN',
                'IUCN Red List of Threatened Species', None,
                'Herpestes javanicus / Urva javanica (Javan Mongoose)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, riwayat_konservasi',
                '2026-12-23'
            ),
            (
                'garangan_merah', 'Daftar Koleksi Lokal',
                'Taman Margasatwa Ragunan', 2025,
                'Data Satwa Mamalia Non Primata per Desember 2025 (tercatat sebagai Herpestes javanicus)',
                'Taman Margasatwa Ragunan',
                None, None, None,
                None,
                'https://ragunanzoo.jakarta.go.id/info-pengunjung/data-satwa/',
                'Institusi Konservasi Lokal',
                'identitas, nama_ilmiah',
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
        print("Data Garangan Merah (garangan_merah) dan 5 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Garangan Merah: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_garangan_merah()
