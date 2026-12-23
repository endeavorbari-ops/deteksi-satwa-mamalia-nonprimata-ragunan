# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_kapibara():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'kapibara',
            'Kapibara',
            'Capybara',
            'Hydrochoerus hydrochaeris',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Rodentia | Famili: Caviidae | Genus: Hydrochoerus | Spesies: Hydrochoerus hydrochaeris',

            # 6-9: 4 Data ringkasan
            'Lahan basah, rawa, tepi sungai, danau, dan padang rumput berair di Amerika Selatan.',
            'Herbivora pemakan rumput, tumbuhan air, kulit kayu, dan aneka buah atau sayuran.',
            'Least Concern (LC) — Risiko Rendah (IUCN Red List, 2016)',
            'Hewan pengerat terbesar di dunia bertubuh gempal tanpa ekor dengan bulu cokelat kasar, kaki agak berselaput, serta mata, hidung, dan telinga sejajar di bagian atas kepala.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Kapibara adalah mamalia pengerat terbesar di dunia—kerabat raksasa dari marmut. Panjang tubuhnya berkisar 1,0–1,3 meter, tinggi bahu 50–62 cm, dan berat badan dewasa umumnya 35–65 kg (betina kadang sedikit lebih berat dari jantan). '
                'Tubuhnya berbentuk seperti tong, tidak memiliki ekor yang terlihat, berbulu cokelat kemerahan hingga keabu-abuan yang kasar, dan memiliki jari kaki sedikit berselaput untuk berenang. '
                'Kapibara jantan dewasa memiliki benjolan kelenjar aroma gelap di atas moncongnya yang disebut morillo.'
            ),
            # 11. habitat_persebaran
            (
                'Kapibara berasal dari sebagian besar wilayah Amerika Selatan di sebelah timur Pegunungan Andes, mulai dari Venezuela dan Kolombia hingga Brasil (terutama kawasan rawa Pantanal), Paraguay, Uruguay, dan Argentina utara. '
                'Mereka adalah satwa semi-akuatik yang selalu hidup dekat sumber air permanen seperti sungai, rawa, danau, serta padang rumput basah.'
            ),
            # 12. pola_hidup
            (
                'Kapibara sangat sosial dan hidup berkelompok secara teratur, biasanya terdiri atas 10–20 ekor yang dipimpin satu jantan dominan bersama beberapa betina, anak-anak, dan jantan subordinat. '
                'Saat musim kemarau ketika sumber air menyusut, beberapa kelompok bisa berkumpul bersama hingga berjumlah puluhan ekor di sekitar genangan tersisa. '
                'Mereka paling aktif mencari makan pada pagi dan sore hari (krepuskular) serta berendam di air pada siang hari yang terik.'
            ),
            # 13. perilaku_karakter
            (
                'Kapibara dikenal memiliki pembawaan tenang, santai, dan mudah bergaul, bahkan sering membiarkan burung bertengger di punggungnya. '
                'Meski terlihat kalem, mereka adalah perenang dan penyelam yang sangat cekatan—ketika merasa terancam, kapibara langsung melompat ke dalam air dan mampu menyelam hingga beberapa menit.'
            ),
            # 14. komunikasi_sosial
            (
                'Kapibara sangat vokal di dalam kelompoknya; mereka berkomunikasi memakai siulan, dengkuran lembut, bunyi klik, rengekan, serta gonggongan tajam untuk memperingatkan kawanan jika ada bahaya. '
                'Kapibara jantan juga rajin menggosokkan kelenjar di atas hidungnya (morillo) ke tumbuhan untuk menandai wilayah dan status dominasi.'
            ),
            # 15. makanan_strategi
            (
                'Kapibara adalah herbivora pemakan rumput dan tumbuhan air yang efisien. '
                'Seperti kelinci dan marmut, mereka melakukan perilaku alami bernama koprofagi—memakan kembali kotoran lunak khususnya di pagi hari—untuk menyerap protein dan vitamin hasil fermentasi bakteri yang belum terserap pada pencernaan pertama.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Mata, lubang hidung, dan telinga kapibara terletak sejajar di bagian atas kepala, memungkinkan tubuhnya terendam seluruhnya di dalam air sementara indranya tetap mengawasi permukaan seperti kuda nil. '
                'Kaki yang sedikit berselaput membantunya berenang cepat dan berjalan di lumpur lunak, sementara gigi serinya terus tumbuh sepanjang hidup dan terjaga rapi karena terus dipakai mengunyah rumput berserat.'
            ),
            # 17. reproduksi_siklus
            (
                'Kapibara umumnya kawin di dalam air dan dapat berkembang biak sepanjang tahun di wilayah yang kaya pakan. '
                'Masa kehamilan berlangsung sekitar 150 hari (5 bulan) dengan jumlah anak rata-rata 3–5 ekor per kelahiran. '
                'Anak kapibara lahir sudah berbulu lengkap dengan mata terbuka, dapat langsung berjalan serta berenang, dan dirawat secara gotong-royong oleh para betina di dalam kelompoknya.'
            ),
            # 18. predator_ancaman
            (
                'Di habitat aslinya di Amerika Selatan, kapibara menjadi mangsa alami bagi jaguar, puma, anakonda, dan kaiman. '
                'Ancaman dari manusia meliputi perburuan untuk daging dan kulit di beberapa wilayah serta konflik dengan lahan pertanian, meski secara umum spesies ini cukup adaptif.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List (2016) menetapkan Kapibara dalam kategori Risiko Rendah atau Least Concern (LC) karena persebarannya sangat luas, populasinya stabil dan melimpah, serta mampu beradaptasi dengan baik di berbagai kawasan lindung maupun lahan basah.'
            ),
            # 20. peran_ekosistem
            (
                'Sebagai herbivora semi-akuatik utama di lahan basah Amerika Selatan, kapibara membantu menjaga keseimbangan vegetasi rumput dan tanaman air sekaligus menjadi sumber mangsa penting bagi predator puncak seperti jaguar dan kaiman.'
            ),
            # 21. fakta_unik
            (
                '• Pengerat terbesar di bumi: Bobotnya bisa melebihi 60 kg, jauh lebih besar dibandingkan kerabat dekatnya yaitu marmut.\n'
                '• Ahli menyelam: Saat menghindar dari predator, kapibara bisa menyelam dan menahan napas di bawah air hingga sekitar 5 menit.\n'
                '• Mengasuh anak bersama-sama: Induk kapibara dalam satu kelompok saling membantu menyusui dan menjaga anak-anak kapibara lain.\n'
                '• Gigi terus tumbuh: Gigi depannya tumbuh tanpa henti sepanjang hayat sehingga perlu terus mengunyah rumput dan kulit kayu agar tidak terlalu panjang.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Karena bersifat sosial dan semi-akuatik, kapibara di penangkaran wajib memiliki kolam air bersih yang cukup dalam untuk berendam dan berenang, area teduh dari panas matahari, teman kelompok sosial, serta pasokan rumput segar dan cabang kayu lunak untuk menjaga kesehatan gigi serinya.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('kapibara',))

        riwayat_konservasi_list = [
            ('kapibara', 1, '1996', 'Lower Risk / Least Concern', 'Risiko Rendah'),
            ('kapibara', 2, '2008', 'Least Concern', 'Risiko Rendah'),
            ('kapibara', 3, '2016', 'Least Concern', 'Risiko Rendah'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('kapibara',))

        referensi_list = [
            (
                'kapibara', 'Status Konservasi IUCN',
                'Reid, F.', 2016,
                'Hydrochoerus hydrochaeris',
                'The IUCN Red List of Threatened Species',
                '2016', None, 'e.T10300A22190005',
                '10.2305/IUCN.UK.2016-2.RLTS.T10300A22190005.en',
                'https://doi.org/10.2305/IUCN.UK.2016-2.RLTS.T10300A22190005.en',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'kapibara', 'Biologi & Morfologi Spesies',
                'Mones, A., & Ojasti, J.', 1986,
                'Hydrochoerus hydrochaeris',
                'Mammalian Species',
                '264', None, '1-7',
                None, None,
                'Jurnal Ilmiah Peer-Reviewed',
                'ciri_fisik, makanan_strategi, reproduksi_siklus, kemampuan_adaptasi',
                '2026-11-20'
            ),
            (
                'kapibara', 'Struktur Sosial & Habitat Pantanal',
                'Alho, C. J. R., & Rondon, N. L.', 1987,
                'Habitats, Population Densities, and Social Structure of Capybaras (Hydrochaeris hydrochaeris, Rodentia) in the Pantanal, Brazil',
                'Revista Brasileira de Zoologia',
                '4', '2', '139-149',
                '10.1590/S0101-81751987000200006',
                'https://doi.org/10.1590/S0101-81751987000200006',
                'Jurnal Ilmiah Peer-Reviewed',
                'habitat_persebaran, pola_hidup, perilaku_karakter',
                '2026-11-20'
            ),
            (
                'kapibara', 'Adaptasi Habitat di Agroekosistem',
                'De Barros Ferraz, K. M. P. M., De Barros Ferraz, S. F., Moreira, J. R., Couto, H. T. Z., & Verdade, L. M.', 2007,
                'Capybara (Hydrochoerus hydrochaeris) Distribution in Agroecosystems: A Cross-Scale Habitat Analysis',
                'Journal of Biogeography',
                '34', None, '223-230',
                '10.1111/j.1365-2699.2006.01568.x',
                'https://doi.org/10.1111/j.1365-2699.2006.01568.x',
                'Jurnal Ilmiah Peer-Reviewed',
                'habitat_persebaran, predator_ancaman',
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
        print("Data Kapibara (kapibara) dan 4 referensi ilmiah berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Kapibara: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_kapibara()