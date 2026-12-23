# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_babirusa():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'babi_rusa',
            'Babirusa',
            'Babirusa',
            'Babyrousa babyrussa',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Artiodactyla | Famili: Suidae | Genus: Babyrousa | Spesies: Babyrousa babyrussa',

            # 6-9: 4 Data ringkasan
            'Hutan hujan tropis dataran rendah, tepi sungai, dan rawa berlumpur di Sulawesi dan pulau-pulau sekitarnya, Indonesia.',
            'Omnivora pemakan buah hutan, akar, dedaunan, jamur, serta serangga dan hewan kecil.',
            'Vulnerable (VU) — Rentan (IUCN Red List)',
            'Babi liar endemik Indonesia bertubuh kekar berkulit abu-abu kecokelatan hampir tanpa bulu, dengan taring atas jantan melengkung menembus kulit moncong ke arah dahi.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Babirusa adalah anggota keluarga babi liar paling unik di dunia yang hanya hidup di Indonesia. '
                'Tubuhnya berbentuk membulat dengan kaki yang relatif ramping dan tinggi bahu sekitar 65–80 cm, panjang tubuh 85–110 cm, serta berat dewasa mencapai 60–100 kg. '
                'Kulitnya berwarna abu-abu kecokelatan yang tebal, berlipat, dan hampir tidak berbulu pada populasi Sulawesi Utara (berbeda dari babirusa Maluku yang berbulu lebih panjang). '
                'Ciri paling ikonik pada pejantan dewasa adalah sepasang taring atas yang tumbuh terus-menerus menembus kulit atas moncong dan melengkung ke belakang mendekati dahi, menyerupai tanduk rusa.'
            ),
            # 11. habitat_persebaran
            (
                'Babirusa merupakan satwa endemik kawasan Wallacea di Indonesia, khususnya Sulawesi bagian utara, tengah, dan pulau-pulau di sekitarnya seperti Kepulauan Togian, Sula, dan Buru. '
                'Mereka menyukai hutan hujan tropis dataran rendah yang rimbun di dekat sungai, rawa, dan sumber air tempat banyak pohon buah tumbuh serta tersedia kubangan garam alami (salt licks).'
            ),
            # 12. pola_hidup
            (
                'Berbeda dari banyak babi hutan lain yang aktif malam hari, babirusa lebih sering aktif pada pagi hingga sore hari (diurnal). '
                'Babirusa betina dan anak-anaknya biasa bergerak dalam kelompok kecil, sedangkan pejantan dewasa cenderung hidup menyendiri dan bertemu betina di lokasi kubangan garam atau area mencari makan.'
            ),
            # 13. perilaku_karakter
            (
                'Babirusa adalah perenang ulung yang sanggup menyeberangi sungai lebar maupun selat sempit antar-pulau. '
                'Mereka gemar berkubang di lumpur untuk menyejukkan tubuh dan membersihkan parasit kulit, serta memiliki kebiasaan unik membangun sarang tidur dari jerami, daun, atau ranting—terutama menjelang betina melahirkan. '
                'Saat bersaing memperebutkan wilayah atau pasangan, pejantan berdiri tegak dengan kedua kaki belakangnya seperti sedang bertinju.'
            ),
            # 14. komunikasi_sosial
            (
                'Babirusa berkomunikasi dengan dengusan pendek, geraman, dan tanda penciuman. '
                "Pejantan sering melakukan perilaku unik bernama 'membajak' (ploughing)—berlutut dan mendorong moncong ke tanah lunak atau pasir sambil mengeluarkan air liur berbusa untuk meninggalkan jejak aroma bagi babirusa lain."
            ),
            # 15. makanan_strategi
            (
                'Babirusa adalah omnivora pemakan buah-buahan hutan (terutama buah pangium/kluwak, ara, dan palem), daun muda, akar, jamur, serta sesekali serangga dan hewan kecil. '
                'Karena moncongnya tidak sekuat babi hutan biasa untuk menggali tanah keras, mereka lebih banyak memungut buah jatuh dan mengaduk lumpur lunak. '
                'Babirusa juga rutin mengunjungi kubangan garam alami di hutan untuk mencukupi kebutuhan mineral natriumnya.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Lambung babirusa memiliki kantong tambahan khusus yang memungkinkan fermentasi daun dan serat tumbuhan lebih baik dibandingkan babi biasa, mirip sistem pencernaan sebagian hewan pemamah biak. '
                'Kaki panjangnya membantu berjalan di tanah rawa dan berenang, sementara taring melengkung pada jantan berfungsi melindungi wajah saat bertarung dengan pejantan lain.'
            ),
            # 17. reproduksi_siklus
            (
                'Dibandingkan babi liar lain yang bisa melahirkan banyak anak sekaligus, babirusa memiliki laju reproduksi sangat lambat. '
                'Masa kehamilan berlangsung sekitar 5 bulan (150–158 hari) dan induk biasanya hanya melahirkan 1 hingga 2 ekor anak. '
                'Menjelang melahirkan, induk menyiapkan sarang yang nyaman dari dedaunan dan ranting untuk melindungi bayinya yang masih lemah.'
            ),
            # 18. predator_ancaman
            (
                'Di alam liar Sulawesi, babirusa dewasa hampir tidak memiliki predator alami selain ular sanca besar yang sesekali mengincar anak babirusa. '
                'Ancaman terbesar datang dari manusia: perburuan liar untuk diambil daging dan taringnya serta hilangnya hutan hujan akibat penebangan komersial, pembukaan lahan pertanian, dan pertambangan.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Babirusa dalam kategori Rentan atau Vulnerable (VU) dengan tren populasi terus menurun (diperkirakan turun sekitar 30% dalam tiga generasi terakhir). '
                'Babirusa dilindungi penuh oleh hukum Indonesia dan menjadi fokus program konservasi internasional Global Species Management Plan (GSMP) yang melibatkan kebun binatang, pemerintah, dan lembaga konservasi dunia.'
            ),
            # 20. peran_ekosistem
            (
                'Sebagai pemakan buah hutan yang aktif menjelajah, babirusa membantu menyebarkan biji berbagai jenis pohon hutan Sulawesi dan menjaga keseimbangan ekosistem lantai hutan hujan tropis.'
            ),
            # 21. fakta_unik
            (
                '• Taring tembus kulit wajah: Taring atas babirusa jantan tidak tumbuh di dalam mulut, melainkan menembus kulit moncong dan terus memanjang melengkung ke arah dahi.\n'
                '• Bertarung gaya tinju: Saat berebut dominasi, dua pejantan berdiri tegak menggunakan kaki belakang dan saling mendorong dengan kaki depan.\n'
                '• Hobi membangun sarang: Babirusa gemar mengumpulkan ranting dan dedaunan untuk membuat tempat tidur yang empuk.\n'
                '• Perenang hebat: Babirusa diketahui mampu berenang melintasi sungai deras bahkan laut sempit antar-pulau.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Di kebun binatang, babirusa membutuhkan kandang luas bertanah lunak dengan kubangan lumpur dan kolam air, area teduh dari terik matahari, bahan sarang seperti jerami atau dedaunan agar dapat menyalurkan naluri membangun sarang, serta variasi pakan buah, sayuran, dan mineral yang seimbang.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('babi_rusa',))

        riwayat_konservasi_list = [
            ('babi_rusa', 1, '1986', 'Vulnerable', 'Rentan'),
            ('babi_rusa', 2, '1988', 'Vulnerable', 'Rentan'),
            ('babi_rusa', 3, '1990', 'Vulnerable', 'Rentan'),
            ('babi_rusa', 4, '1994', 'Vulnerable', 'Rentan'),
            ('babi_rusa', 5, '1996', 'Vulnerable', 'Rentan'),
            ('babi_rusa', 6, '2008', 'Vulnerable', 'Rentan'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('babi_rusa',))

        referensi_list = [
            (
                'babi_rusa', 'Status Konservasi IUCN',
                'Macdonald, A. A., Burton, J., & Leus, K.', 2008,
                'Babyrousa babyrussa',
                'The IUCN Red List of Threatened Species',
                '2008', None, 'e.T2461A9441445',
                '10.2305/IUCN.UK.2008.RLTS.T2461A9441445.en',
                'https://doi.org/10.2305/IUCN.UK.2008.RLTS.T2461A9441445.en',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, taksonomi, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'babi_rusa', 'Organisasi Sosial & Kubangan Garam',
                'Clayton, L., & Macdonald, D. W.', 1999,
                'Social organization of the babirusa (Babyrousa babyrussa) and their use of salt licks in Sulawesi, Indonesia',
                'Journal of Mammalogy',
                '80', '4', '1147-1157',
                '10.2307/1383165',
                'https://doi.org/10.2307/1383165',
                'Jurnal Ilmiah Peer-Reviewed',
                'pola_hidup, makanan_strategi, habitat_persebaran',
                '2026-11-20'
            ),
            (
                'babi_rusa', 'Observasi Papan Informasi Lapangan',
                'Taman Margasatwa Ragunan', 2026,
                'Papan Informasi Konservasi Melestarikan Babirusa (Babyrousa babyrussa)',
                'Dokumentasi Lapangan Taman Margasatwa Ragunan',
                None, None, None,
                None,
                None,
                'Institusi Konservasi Lokal (Observasi Lapangan)',
                'predator_ancaman, status_konservasi',
                '2026-11-05'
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
        print("Data Babirusa (babi_rusa) dan 3 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Babirusa: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_babirusa()
