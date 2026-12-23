# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_kancil():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'kancil',
            'Kancil',
            'Lesser Mouse-deer',
            'Tragulus kanchil',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Artiodactyla | Famili: Tragulidae | Genus: Tragulus | Spesies: Tragulus kanchil',

            # 6-9: 4 Data ringkasan
            'Lantai hutan hujan tropis dataran rendah, hutan sekunder rapat, dan tepi sungai di Asia Tenggara termasuk Sumatera, Jawa, dan Kalimantan.',
            'Herbivora pemilih pemakan buah jatuh, pucuk daun muda, bunga, jamur, dan tunas lantai hutan.',
            'Least Concern (LC) — Risiko Rendah (IUCN Red List)',
            'Mamalia berkuku terkecil di dunia seukuran kelinci besar dengan kaki sangat ramping bak pensil, tanpa tanduk, corak garis putih di leher, dan taring kecil memanjang pada jantan.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Kancil adalah mamalia berkuku (ungulata) paling mungil di dunia. '
                'Panjang tubuhnya hanya sekitar 40–48 cm, tinggi bahu sekitar 20 cm, dan berat badan berkisar 1,5–2,5 kg—kira-kira seukuran kelinci dewasa. '
                'Tubuhnya membulat dengan punggung agak melengkung, berbulu halus cokelat kemerahan keemasan, perut putih, dan corak garis putih bersih berbentuk huruf V di tenggorokan serta dada. '
                'Kancil tidak memiliki tanduk maupun ranggah; sebagai gantinya, kancil jantan memiliki sepasang gigi taring atas yang memanjang sedikit keluar dari bibir.'
            ),
            # 11. habitat_persebaran
            (
                'Kancil (Tragulus kanchil) tersebar luas di Asia Tenggara, mulai dari Myanmar, Thailand, Kamboja, Vietnam, dan Semenanjung Malaysia hingga Indonesia di Pulau Sumatera, Kalimantan, dan sebagian pulau kecil sekitarnya (di Jawa juga dikenal kerabat dekatnya, Tragulus javanicus). '
                'Mereka menyukai lantai hutan hujan tropis yang lebat, lembap, dan dekat sumber air.'
            ),
            # 12. pola_hidup
            (
                'Kancil hidup menyendiri (soliter) atau berpasangan sementara, dan membuat jalur setapak kecil menyerupai terowongan di balik semak belukar rapat. '
                'Mereka bisa aktif pada siang hari di hutan yang tenang, namun sering bergeser menjadi aktif di malam hari (nokturnal) di wilayah yang dekat dengan manusia.'
            ),
            # 13. perilaku_karakter
            (
                'Sesuai kisah rakyat Nusantara, kancil memang sangat waspada, lincah, dan cerdik menghindar dari bahaya. '
                'Saat merasa terancam, kancil diam membeku menyatu dengan dedaunan kering atau langsung melesat zig-zag ke balik semak lebat, bahkan tak ragu menceburkan diri ke sungai dan berenang menjauh.'
            ),
            # 14. komunikasi_sosial
            (
                'Kancil menandai wilayahnya menggunakan kelenjar aroma di bawah dagu serta urine. '
                'Ketika merasa cemas atau memperingatkan bahaya, kancil mengentakkan kaki mungilnya cepat-cepat ke lantai hutan (hingga beberapa ketukan per detik) dan sesekali mengeluarkan suara pekikan melengking saat tertangkap.'
            ),
            # 15. makanan_strategi
            (
                'Sebagai pemakan selektif di lantai hutan, kancil menyukai makanan lunak bernutrisi tinggi: buah-buahan hutan yang jatuh dari tajuk pohon (seperti buah ara), pucuk daun muda, bunga, tunas, serta jamur. '
                'Berbeda dari sapi atau rusa sejati yang memiliki empat ruang lambung, kancil hanya memiliki tiga ruang lambung yang berfungsi efektif.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Tubuhnya yang mungil berbentuk seperti peluru dengan bagian belakang sedikit lebih tinggi memungkinkannya melesat cepat di celah semak berduri yang tak bisa dilalui predator besar. '
                'Kaki rampingnya yang bertumpu di ujung kuku kecil memungkinkannya melangkah nyaris tanpa suara di atas dedaunan kering.'
            ),
            # 17. reproduksi_siklus
            (
                'Kancil betina dapat berkembang biak sepanjang tahun dan bahkan bisa kembali kawin hanya dalam beberapa jam hingga hari setelah melahirkan. '
                'Masa kehamilan berlangsung sekitar 4,5–5 bulan dan induk biasanya melahirkan satu ekor anak. '
                'Anak kancil lahir sudah sangat berkembang dan mampu berdiri sendiri dalam waktu kurang dari satu jam setelah lahir.'
            ),
            # 18. predator_ancaman
            (
                'Karena bertubuh kecil dan tidak bertanduk, kancil menjadi mangsa bagi banyak predator hutan seperti harimau, macan dahan, ular sanca, biawak besar, anjing hutan, dan elang. '
                'Ancaman utama dari manusia adalah perburuan menggunakan jerat untuk diambil dagingnya serta hilangnya hutan hujan dataran rendah.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Kancil (Tragulus kanchil) dalam kategori Risiko Rendah atau Least Concern (LC) karena sebarannya masih luas dan mampu bertahan di hutan sekunder, namun di Indonesia satwa ini tetap dilindungi oleh hukum karena tekanan perburuan yang tinggi.'
            ),
            # 20. peran_ekosistem
            (
                'Kancil berperan penting sebagai penyebar biji buah-buahan lantai hutan dan menjadi mata rantai makanan yang vital bagi keberlangsungan berbagai karnivora hutan hujan tropis.'
            ),
            # 21. fakta_unik
            (
                '• Mamalia berkuku terkecil di dunia: Beratnya hanya sekitar 2 kg dengan kaki seramping pensil.\n'
                "• Bukan rusa sejati dan tidak bertanduk: Meski dalam bahasa Inggris disebut 'mouse-deer' (rusa tikus), kancil masuk keluarga tersendiri (Tragulidae) dan pejantannya punya taring kecil alih-alih ranggah.\n"
                '• Bisa berenang dan menyelam: Saat terdesak predator, kancil sanggup berenang menyeberangi sungai bahkan berjalan di dasar air dangkal sejenak.\n'
                '• Mengetuk lantai saat gugup: Kancil mengentakkan kukunya cepat-cepat ke tanah sebagai sinyal kewaspadaan.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Karena sifatnya sangat pemalu dan mudah terkejut, kancil di kebun binatang membutuhkan kandang yang tenang dengan banyak semak rimbun dan tempat bersembunyi, alas tanah alami yang lembut bagi kaki mungilnya, serta pakan buah potong, pucuk daun segar, dan sayuran bernutrisi.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('kancil',))

        riwayat_konservasi_list = [
            ('kancil', 1, '1996', 'Lower Risk / Least Concern', 'Risiko Rendah'),
            ('kancil', 2, '2008', 'Least Concern', 'Risiko Rendah'),
            ('kancil', 3, '2015', 'Least Concern', 'Risiko Rendah'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('kancil',))

        referensi_list = [
            (
                'kancil', 'Status Konservasi IUCN',
                'IUCN Red List of Threatened Species', None,
                'Tragulus kanchil (Lesser Oriental Chevrotain)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'kancil', 'Taksonomi Mamalia',
                'Mammal Diversity Database (ASM)', 2025,
                'Tragulus kanchil (Raffles, 1821)',
                'American Society of Mammalogists',
                None, None, None,
                None,
                'https://www.mammaldiversity.org/',
                'Basis Data Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah',
                '2026-11-20'
            ),
            (
                'kancil', 'Daftar Koleksi Lokal',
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
        print("Data Kancil (kancil) dan 3 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Kancil: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_kancil()
