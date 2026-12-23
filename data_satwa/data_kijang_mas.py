# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_kijang_mas():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'kijang_mas',
            'Kijang Mas',
            'Southern Red Muntjac (Barking Deer)',
            'Muntiacus muntjak',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Artiodactyla | Famili: Cervidae | Genus: Muntiacus | Spesies: Muntiacus muntjak',

            # 6-9: 4 Data ringkasan
            'Hutan hujan tropis dataran rendah hingga pegunungan, hutan sekunder, dan semak belukar rapat di Pulau Sumatera, Jawa, Kalimantan, Bali, hingga Semenanjung Malaysia.',
            'Herbivora pemilih pemakan pucuk daun, rumput muda, bunga, buah hutan jatuh, dan tunas semak.',
            'Least Concern (LC) — Risiko Rendah (IUCN Red List)',
            'Rusa berukuran kecil berbulu halus cokelat kemerahan keemasan dengan ranggah pendek bercabang dua, garis gelap berbentuk huruf V di dahi, dan gigi taring atas kecil pada pejantan.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Kijang Mas atau Kijang Muncak (Muntiacus muntjak) adalah spesies rusa bertubuh mungil dan ramping. '
                'Tinggi bahunya berkisar 45–60 cm dengan panjang tubuh 90–110 cm dan berat dewasa sekitar 15–28 kg. '
                'Bulunya pendek, halus, dan mengilap berwarna cokelat kemerahan hingga kuning keemasan di punggung dengan perut dan bawah ekor putih bersih. '
                'Pejantan mudah dikenali dari ranggah pendek bercabang dua yang tumbuh di atas tangkai bertulang berbulu (pedikel), garis gelap berbentuk V di wajah, serta sepasang gigi taring atas melengkung kecil yang menyembul dari bibir atas.'
            ),
            # 11. habitat_persebaran
            (
                'Kijang Muncak tersebar di kawasan Sunda, meliputi Semenanjung Malaysia, Thailand bagian selatan, serta Indonesia di Pulau Sumatera, Jawa, Bali, Lombok, dan Kalimantan. '
                'Mereka menghuni lantai hutan primer, hutan sekunder, hutan pegunungan, hingga semak belukar rapat yang berdekatan dengan sumber air.'
            ),
            # 12. pola_hidup
            (
                'Kijang Mas lebih sering hidup menyendiri (soliter) atau berpasangan dengan wilayah jelajah yang dijaga tetap. '
                'Mereka dapat aktif baik pada siang maupun malam hari, dengan puncak aktivitas mencari makan umumnya pada pagi hari dan menjelang senja (krepuskular).'
            ),
            # 13. perilaku_karakter
            (
                "Kijang terkenal sangat waspada dan memiliki suara panggilan khas seperti gonggongan anjing sehingga dijuluki 'barking deer'. "
                'Saat berlari menghindar di dalam hutan, mereka mengangkat ekornya yang bagian bawahnya putih mencolok sebagai tanda kewaspadaan. '
                'Pejantan menggunakan taring atasnya yang tajam—selain ranggah pendeknya—saat mempertahankan wilayah dari pejantan saingan.'
            ),
            # 14. komunikasi_sosial
            (
                'Ketika mencium bau predator seperti harimau atau macan tutul, Kijang Mas mengeluarkan gonggongan keras berulang-ulang yang bisa berlangsung cukup lama untuk memberi tahu predator bahwa keberadaannya telah ketahuan. '
                'Mereka juga aktif menggosokkan kelenjar bau besar di bawah mata dan dahinya ke ranting pohon untuk menandai batas wilayah.'
            ),
            # 15. makanan_strategi
            (
                'Kijang Mas adalah herbivora pemilih yang menyukai pakan lunak kaya gizi, seperti tunas daun muda, rumput hijau, bunga, biji-bijian, kulit kayu lunak, serta buah-buahan hutan yang jatuh ke lantai hutan.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Ukuran tubuh yang ringkas dan ranggah yang pendek tidak mudah tersangkut ranting, memudahkan kijang bergerak lincah menerobos semak hutan tropis yang sangat lebat. '
                'Warna bulu cokelat keemasan menyatu apik dengan serasah daun kering di lantai hutan.'
            ),
            # 17. reproduksi_siklus
            (
                'Kijang dapat berkembang biak sepanjang tahun. '
                'Setelah masa kehamilan sekitar 6 bulan (180 hari), induk melahirkan 1 ekor anak (jarang kembar) di balik semak belukar rapat. '
                'Anak kijang terlahir berbintik-bintik putih untuk berkamuflase dan disembunyikan induknya di semak sampai cukup lincah mengikuti induknya menjelajah.'
            ),
            # 18. predator_ancaman
            (
                'Di alam liar, Kijang Mas menjadi satwa mangsa penting bagi harimau, macan tutul Jawa, macan dahan, ajag, dan ular sanca besar. '
                'Ancaman dari manusia terutama berupa perburuan liar untuk konsumsi daging dan penyusutan habitat hutan di Pulau Jawa, Sumatera, dan Kalimantan.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Muntiacus muntjak dalam kategori Risiko Rendah atau Least Concern (LC) karena sebarannya masih luas, tetapi di Indonesia Kijang Muncak tetap masuk daftar satwa dilindungi oleh hukum nasional karena tekanan perburuan lokal yang cukup tinggi.'
            ),
            # 20. peran_ekosistem
            (
                'Kijang Mas membantu menyebarkan biji buah-buahan hutan dan menjadi salah satu sumber mangsa utama yang menjaga kelangsungan hidup karnivora besar langka seperti Harimau Sumatera dan Macan Tutul Jawa.'
            ),
            # 21. fakta_unik
            (
                "• Rusa yang menggonggong: Suara peringatannya mirip gonggongan anjing keras sehingga dijuluki 'barking deer' di seluruh dunia.\n"
                '• Punya taring sekaligus ranggah: Pejantan kijang memiliki taring atas kecil yang justru sering lebih diandalkan daripada ranggahnya saat berkelahi.\n'
                '• Tanda huruf V di wajah: Kijang memiliki alur kelenjar bau berwarna gelap berbentuk huruf V di antara kedua matanya.\n'
                '• Berlari menunduk lincah: Ranggahnya yang pendek memungkinkannya melesat cepat di semak lebat tanpa tersangkut.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Karena bersifat teritorial dan agak pemalu, Kijang Mas di kebun binatang memerlukan kandang teduh bervegetasi semak untuk bersembunyi, alas tanah alami, pakan dedaunan segar, rumput, dan buah, serta pemisahan pejantan dewasa agar tidak saling melukai dengan taringnya.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('kijang_mas',))

        riwayat_konservasi_list = [
            ('kijang_mas', 1, '1996', 'Lower Risk / Least Concern', 'Risiko Rendah'),
            ('kijang_mas', 2, '2008', 'Least Concern', 'Risiko Rendah'),
            ('kijang_mas', 3, '2016', 'Least Concern', 'Risiko Rendah'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('kijang_mas',))

        referensi_list = [
            (
                'kijang_mas', 'Status Konservasi IUCN',
                'IUCN Red List of Threatened Species', None,
                'Muntiacus muntjak (Southern Red Muntjac)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'kijang_mas', 'Taksonomi Mamalia',
                'Mammal Diversity Database (ASM)', 2025,
                'Muntiacus muntjak (Zimmermann, 1780)',
                'American Society of Mammalogists',
                None, None, None,
                None,
                'https://www.mammaldiversity.org/',
                'Basis Data Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah',
                '2026-11-20'
            ),
            (
                'kijang_mas', 'Daftar Koleksi Lokal',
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
        print("Data Kijang Mas (kijang_mas) dan 3 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Kijang Mas: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_kijang_mas()
