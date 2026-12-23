# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_watusi():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'watusi',
            'Sapi Watusi',
            'Ankole-Watusi Cattle',
            'Bos taurus (ras domestik Ankole-Watusi)',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Artiodactyla | Famili: Bovidae | Genus: Bos | Spesies: Bos taurus (kelompok Sanga Afrika / Ankole-Watusi)',

            # 6-9: 4 Data ringkasan
            'Padang rumput savana dan wilayah penggembalaan di Afrika Timur dan Tengah (Uganda, Rwanda, Burundi, Tanzania, dan Kongo).',
            'Herbivora pemamah biak pemakan rumput, jerami, daun semak, dan hijauan savana.',
            'Not Evaluated (NE) — Satwa Domestik (Tidak dinilai dalam IUCN Red List)',
            'Ras sapi domestik khas Afrika bertubuh sedang dengan sepasang tanduk raksasa melengkung lebar ke atas yang sangat panjang dan tebal, serta bulu pendek umumnya berwarna cokelat kemerahan atau belang.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Sapi Watusi atau Ankole-Watusi adalah ras sapi domestik legendaris asal Afrika yang langsung memukau mata berkat ukuran tanduknya yang luar biasa besar. '
                'Rentang dari ujung ke ujung tanduknya umumnya mencapai 1,6–2,4 meter (pada individu tertentu bisa melampaui 2,5 meter dengan lingkar pangkal sangat tebal), dimiliki baik oleh jantan maupun betina. '
                'Tubuhnya berukuran sedang dan ramping dengan tinggi bahu sekitar 1,3–1,5 meter serta berat dewasa berkisar 400–730 kg, berbulu pendek mengilap berwarna cokelat kemerahan tua (kadang hitam, putih, atau belang), dan memiliki lipatan gelambir di bawah leher.'
            ),
            # 11. habitat_persebaran
            (
                'Sapi Watusi berasal dari wilayah Danau-Danau Besar di Afrika Timur dan Tengah—khususnya Uganda, Rwanda, Burundi, Tanzania barat laut, dan Republik Demokratik Kongo—tempat mereka telah dipelihara selama ribuan tahun oleh masyarakat tradisional Ankole dan Tutsi. '
                'Kini ras sapi ikonik ini juga banyak dipelihara di kebun binatang dan peternakan konservasi di seluruh dunia.'
            ),
            # 12. pola_hidup
            (
                'Sapi Watusi bersifat sosial dan hidup tenang dalam kawanan. '
                'Mereka aktif merumput pada pagi dan sore hari di padang terbuka (diurnal), lalu beristirahat di tempat teduh sambil memamah biak saat siang terik.'
            ),
            # 13. perilaku_karakter
            (
                'Meski tanduknya tampak menakutkan, Sapi Watusi umumnya berwatak tenang dan jinak bila dirawat dengan baik. '
                'Di padang penggembalaan Afrika, kawanan Watusi menunjukkan perilaku perlindungan kelompok yang kuat: saat malam hari, sapi dewasa biasa tidur melingkar dengan anak-anaknya berada aman di tengah lingkaran untuk menghalau predator.'
            ),
            # 14. komunikasi_sosial
            (
                'Seperti ras sapi pada umumnya, Sapi Watusi berkomunikasi lewat lenguhan (mooing), dengusan, serta bahasa tubuh—termasuk menggerakkan kepala dan menampilkan tanduknya untuk mengatur urutan dominasi tanpa harus saling melukai.'
            ),
            # 15. makanan_strategi
            (
                'Sebagai herbivora ruminansia berlambung empat, Sapi Watusi sangat tangguh dan hemat pakan. '
                'Mereka mampu bertahan hidup dengan memakan rumput kering berkualitas rendah, jerami, dan daun semak savana yang tidak cukup bergizi bagi banyak ras sapi modern Eropa.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Tanduk raksasa Sapi Watusi tidak padat seluruhnya seperti batu, melainkan memiliki struktur berongga mirip sarang lebah (honeycomb) di bagian dalam yang dipenuhi jaringan pembuluh darah. '
                'Desain alami ini membuat tanduknya jauh lebih ringan dari tampilannya sekaligus bekerja persis seperti radiator pendingin: darah hangat yang mengalir ke tanduk didinginkan oleh angin sebelum kembali ke tubuh sehingga Sapi Watusi sangat tahan terhadap panas ekstrem Afrika.'
            ),
            # 17. reproduksi_siklus
            (
                'Masa kehamilan Sapi Watusi berlangsung sekitar 9 bulan (sekitar 280–285 hari) dan induk melahirkan satu ekor anak seberat sekitar 15–23 kg. '
                'Anak sapi lahir tanpa tanduk (hanya tonjolan kecil), lalu tanduknya mulai tumbuh pesat sejak usia beberapa bulan dan terus memanjang selama bertahun-tahun.'
            ),
            # 18. predator_ancaman
            (
                'Sebagai satwa ternak domestik di Afrika, ancaman di padang penggembalaan tradisional meliputi predator liar seperti singa dan hiena serta penyakit ternak, sementara secara genetik tantangannya adalah persilangan dengan sapi komersial yang dapat mengikis kemurnian ras Ankole-Watusi asli.'
            ),
            # 19. status_konservasi
            (
                'Sebagai ras sapi domestik (Bos taurus), Sapi Watusi berstatus Not Evaluated (NE) atau tidak masuk penilaian ancaman kepunahan satwa liar IUCN Red List. '
                'Meski begitu, pelestarian ras murninya sangat penting untuk menjaga kekayaan genetik ternak tradisional Afrika yang tahan panas dan kekeringan.'
            ),
            # 20. peran_ekosistem
            (
                'Di habitat penggembalaan tradisionalnya di Afrika, kawanan Sapi Watusi membantu menjaga padang rumput terbuka dan menyuburkan tanah melalui pupuk organik alami, sekaligus memiliki peran sosial-budaya yang sangat penting bagi masyarakat setempat.'
            ),
            # 21. fakta_unik
            (
                "• Tanduk berfungsi sebagai 'AC alami': Di dalam tanduk raksasanya mengalir banyak pembuluh darah dalam struktur berongga yang mendinginkan suhu tubuh di bawah terik matahari Afrika.\n"
                '• Lebih ringan daripada kelihatannya: Struktur sarang lebah di dalam tanduk membuat kepala Sapi Watusi tetap mampu menopang tanduk selebar lebih dari 2 meter dengan nyaman.\n'
                "• Dijuluki 'Sapi Para Raja': Di Rwanda dan Burundi kuno, kawanan Watusi melambangkan kehormatan, kekayaan, dan prestise keluarga kerajaan.\n"
                '• Tahan pakan kering: Sapi Watusi tetap bisa sehat hanya dengan rumput savana kering dan air terbatas.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Di kebun binatang, Sapi Watusi membutuhkan kandang terbuka luas tanpa celah sempit yang dapat membuat tanduk lebarnya tersangkut, tempat berteduh yang lapang, teman kelompok sosial, serta pasokan rumput, jerami, air minum bersih, dan mineral yang memadai.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('watusi',))

        riwayat_konservasi_list = [
            ('watusi', 1, 'Saat ini', 'Not Evaluated (NE)', 'Satwa Domestik (Tidak Dinilai IUCN)'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('watusi',))

        referensi_list = [
            (
                'watusi', 'Status Taksonomi Domestik IUCN',
                'IUCN Red List of Threatened Species', None,
                'Status Domestik Bos taurus / ras Ankole-Watusi (Not Evaluated)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'watusi', 'Taksonomi Mamalia',
                'Mammal Diversity Database (ASM)', 2025,
                'Bos taurus Linnaeus, 1758',
                'American Society of Mammalogists',
                None, None, None,
                None,
                'https://www.mammaldiversity.org/',
                'Basis Data Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah',
                '2026-11-20'
            ),
            (
                'watusi', 'Daftar Koleksi Lokal',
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
        print("Data Sapi Watusi (watusi) dan 3 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Sapi Watusi: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_watusi()
