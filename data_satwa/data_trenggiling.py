# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_trenggiling():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'trenggiling',
            'Trenggiling',
            'Sunda Pangolin',
            'Manis javanica',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Pholidota | Famili: Manidae | Genus: Manis | Spesies: Manis javanica',

            # 6-9: 4 Data ringkasan
            'Hutan hujan tropis primer dan sekunder, semak, serta kebun berpepohonan di Asia Tenggara termasuk Pulau Sumatera, Jawa, Kalimantan, dan Bali.',
            'Insektivora sejati pemakan semut, rayap, serta telur dan larvanya.',
            'Critically Endangered (CR) — Kritis (IUCN Red List)',
            'Satu-satunya kelompok mamalia bersisik sejati di dunia; tubuhnya dilapisi sisik keras bertumpuk mirip baju zirah cokelat, bermoncong runcing tanpa gigi, bercakar penggali panjang, dan berekor pemegang dahan.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Trenggiling Sunda (Manis javanica) adalah satu-satunya mamalia sejati yang seluruh punggung, sisi tubuh, hingga ekornya dilapisi sisik keras bertumpuk menyerupai baju zirah atau buah pinus. '
                'Sisik-sisik berwarna cokelat kekuningan hingga abu-abu tersebut terbuat dari keratin—bahan yang sama dengan kuku dan rambut manusia. '
                'Panjang kepala dan tubuhnya sekitar 40–65 cm dengan ekor panjang 35–56 cm dan berat badan dewasa umumnya 4–7 kg. '
                'Moncongnya memanjang meruncing tanpa satu pun gigi di dalam mulut, sedangkan kaki depannya dilengkapi cakar panjang melengkung yang amat kuat.'
            ),
            # 11. habitat_persebaran
            (
                'Trenggiling Sunda tersebar luas di Asia Tenggara, meliputi Myanmar, Thailand, Laos, Kamboja, Vietnam, Semenanjung Malaysia, Singapura, Brunei, serta Indonesia (Sumatera, Jawa, Kalimantan, Bali, dan beberapa pulau sekitarnya). '
                'Mereka mendiami hutan hujan tropis primer dan sekunder, kebun rakyat, hingga semak yang banyak memiliki sarang semut dan rayap serta pohon berlubang.'
            ),
            # 12. pola_hidup
            (
                'Trenggiling hidup menyendiri (soliter) dan sangat pemalu, aktif berburu serangga pada malam hari (nokturnal) baik di lantai hutan maupun memanjat batang pohon (semi-arboreal). '
                'Pada siang hari, mereka tidur melingkar di dalam lubang pohon tinggi atau liang tanah yang terlindung.'
            ),
            # 13. perilaku_karakter
            (
                'Trenggiling sama sekali tidak agresif. '
                'Saat menghadapi ancaman predator seperti harimau atau anjing liar, mereka menggulung tubuhnya rapat-rapat menjadi bola lapis baja yang nyaris mustahil dibuka, sambil menyembunyikan kepala dan perut lunaknya di bagian dalam. '
                'Sayangnya, perilaku menggulung ini justru membuat mereka amat mudah dipungut oleh pemburu liar manusia.'
            ),
            # 14. komunikasi_sosial
            (
                'Karena penglihatannya kurang tajam dan hidup menyendiri, trenggiling sangat mengandalkan indra penciuman untuk berkomunikasi dan melacak sesamanya lewat penandaan bau dari urine, kotoran, serta kelenjar aroma di dekat pangkal ekornya.'
            ),
            # 15. makanan_strategi
            (
                'Trenggiling adalah pemakan semut dan rayap sejati (myrmecophage). '
                'Dengan penciuman super tajam, mereka menemukan sarang semut atau rayap, membongkarnya menggunakan cakar depan yang kuat, lalu menjulurkan lidahnya yang tipis, lengket, dan luar biasa panjang (bisa melebihi panjang kepalanya sendiri) untuk menjilat ribuan semut serta rayap. '
                'Karena tidak bergigi, lambungnya berotot tebal dan menelan sedikit kerikil kecil untuk membantu menggiling serangga di dalam perut.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Selain baju zirah sisik pelindung, trenggiling mampu menutup lubang hidung dan telinganya rapat-rapat serta memiliki kelopak mata tebal agar tidak digigit semut dan rayap saat membongkar sarang. '
                'Ekornya yang panjang bersifat semi-prehensil untuk membantu mencengkeram dahan saat memanjat pohon, dan cakar panjangnya dilipat ke dalam saat berjalan di tanah agar tetap tajam.'
            ),
            # 17. reproduksi_siklus
            (
                'Trenggiling memiliki laju reproduksi lambat: setelah masa kehamilan sekitar 4–5 bulan (bisa bervariasi), induk umumnya hanya melahirkan satu ekor anak per kelahiran. '
                'Bayi trenggiling lahir dengan sisik yang masih lunak dan pucat, lalu mengeras dalam beberapa hari. '
                'Saat induknya menjelajah di malam hari, anak trenggiling ikut menumpang dengan berpegangan erat di pangkal ekor induknya.'
            ),
            # 18. predator_ancaman
            (
                'Meski baju zirah sisiknya efektif menghalau predator alami seperti harimau dan macan dahan, trenggiling justru menjadi mamalia yang paling banyak diperdagangkan secara ilegal di dunia. '
                'Perburuan besar-besaran untuk diambil dagingnya dan sisiknya (yang secara keliru dipercaya sebagai obat tradisional, padahal kandungannya hanyalah keratin seperti kuku) serta hilangnya hutan menjadi ancaman yang sangat mematikan.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Trenggiling Sunda (Manis javanica) berstatus Kritis atau Critically Endangered (CR) dengan tren populasi merosot tajam. '
                'Satwa ini dilindungi penuh oleh hukum Indonesia dan seluruh perdagangan komersial internasionalnya dilarang total di bawah CITES Appendix I.'
            ),
            # 20. peran_ekosistem
            (
                "Trenggiling adalah 'penjaga hutan alami' yang mengonsumsi jutaan semut dan rayap per tahun, sehingga mencegah kerusakan pohon hutan akibat serangan rayap sekaligus menggemburkan tanah melalui aktivitas penggaliannya."
            ),
            # 21. fakta_unik
            (
                '• Satu-satunya mamalia bersisik: Sisik trenggiling terbuat dari keratin—persis bahan penyusun kuku manusia, bukan obat ajaib.\n'
                '• Tanpa satu pun gigi: Trenggiling tidak mengunyah di mulut, melainkan melumat serangga di dalam lambung berotot dengan bantuan kerikil halus.\n'
                '• Lidah super panjang berakar di rongga dada: Lidahnya yang sangat panjang dan lengket tersimpan hingga jauh ke dalam rongga dada saat ditarik masuk.\n'
                '• Menggendong bayi di ekor: Anak trenggiling kecil biasa menumpang di pangkal ekor induknya saat berkeliling hutan di malam hari.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Trenggiling adalah satwa yang sangat sensitif terhadap stres dan memiliki kebutuhan pakan khusus yang amat sulit dipenuhi di luar alam liar. '
                'Perawatan konservasinya memerlukan lingkungan gelap yang tenang, suhu dan kelembapan stabil, tempat memanjat serta substrat tanah untuk menggali, dan formulasi nutrisi khusus pengganti semut dan rayap yang diawasi ketat oleh dokter hewan.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('trenggiling',))

        riwayat_konservasi_list = [
            ('trenggiling', 1, '1996', 'Lower Risk / Near Threatened', 'Hampir Terancam'),
            ('trenggiling', 2, '2008', 'Endangered', 'Terancam Kepunahan'),
            ('trenggiling', 3, '2014', 'Critically Endangered', 'Sangat Terancam Kepunahan'),
            ('trenggiling', 4, '2019', 'Critically Endangered', 'Sangat Terancam Kepunahan'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('trenggiling',))

        referensi_list = [
            (
                'trenggiling', 'Status Konservasi IUCN',
                'IUCN Red List of Threatened Species', None,
                'Manis javanica (Sunda Pangolin)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'trenggiling', 'Taksonomi Mamalia',
                'Mammal Diversity Database (ASM)', 2025,
                'Manis javanica Desmarest, 1822',
                'American Society of Mammalogists',
                None, None, None,
                None,
                'https://www.mammaldiversity.org/',
                'Basis Data Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah',
                '2026-11-20'
            ),
            (
                'trenggiling', 'Daftar Koleksi Lokal',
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
        print("Data Trenggiling (trenggiling) dan 3 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Trenggiling: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_trenggiling()
