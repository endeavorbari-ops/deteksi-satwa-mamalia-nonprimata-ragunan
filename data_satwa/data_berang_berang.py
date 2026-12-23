# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_berang_berang():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'berang_berang',
            'Berang-berang',
            'Asian Small-clawed Otter',
            'Aonyx cinereus',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Carnivora | Famili: Mustelidae | Genus: Aonyx | Spesies: Aonyx cinereus',

            # 6-9: 4 Data ringkasan
            'Sungai air tawar, rawa, lahan basah, hutan bakau (mangrove), hingga persawahan di Asia Selatan dan Asia Tenggara termasuk Indonesia.',
            'Karnivora semi-akuatik pemakan kepiting, kerang, siput, udang, ikan kecil, dan katak.',
            'Vulnerable (VU) — Rentan (IUCN Red List)',
            'Spesies berang-berang terkecil di dunia bertubuh ramping cokelat keabu-abuan dengan cakar sangat mungil, jari sangat cekatan, dan selaput kaki hanya sebagian.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Berang-berang Cakar Kecil adalah spesies berang-berang paling mungil di dunia. '
                'Panjang total tubuh hingga ekornya berkisar 70–90 cm dengan berat badan hanya 2,5–5 kg. '
                'Bulunya rapat, tahan air, dan berwarna cokelat gelap keabu-abuan dengan warna lebih terang (krem hingga keputihan) pada bagian pipi, tenggorokan, dan dada. '
                'Sesuai namanya, kuku atau cakarnya sangat kecil dan tumpul serta selaput jarinya tidak penuh, membuat jari-jari depannya sangat lentur layaknya tangan kecil.'
            ),
            # 11. habitat_persebaran
            (
                'Satwa ini tersebar luas dari India bagian selatan dan Himalaya hingga Asia Tenggara, termasuk Pulau Sumatera, Jawa, dan Kalimantan di Indonesia. '
                'Mereka menghuni perairan dangkal berarus tenang seperti rawa air tawar, sungai kecil, hutan mangrove, muara, hingga saluran irigasi persawahan yang masih memiliki vegetasi rimbun di tepiannya.'
            ),
            # 12. pola_hidup
            (
                'Berang-berang Cakar Kecil adalah satwa yang sangat sosial dan hidup dalam kelompok keluarga besar yang erat—biasanya terdiri atas pasangan induk monogami bersama anak-anak dari beberapa kelahiran (bisa mencapai belasan ekor). '
                'Mereka aktif terutama pada pagi, sore, hingga malam hari untuk berenang, mencari makan, dan bermain bersama di tepi air.'
            ),
            # 13. perilaku_karakter
            (
                'Hewan ini terkenal cerdas, ceria, dan gemar bermain—seperti bermain kerikil atau meluncur di tepi lumpur. '
                'Semua anggota keluarga bekerja sama menjaga wilayah, saling membersihkan bulu, serta ikut mengasuh dan mengajari adik-adiknya berenang.'
            ),
            # 14. komunikasi_sosial
            (
                'Kelompok berang-berang sangat cerewet dan memiliki lebih dari selusin variasi suara—mulai dari cicitan lembut, rengekan, hingga jeritan peringatan saat ada bahaya. '
                'Mereka juga menandai wilayah sungai dengan kotoran (spraints) dan kelenjar aroma di dekat pangkal ekornya.'
            ),
            # 15. makanan_strategi
            (
                'Berbeda dari berang-berang besar yang mengejar ikan cepat dengan mulut, Berang-berang Cakar Kecil lebih banyak menggunakan jari depannya yang super peka untuk meraba celah batu dan lumpur mencari kepiting, kerang, siput, udang, katak, serta ikan kecil. '
                'Gigi geraham belakangnya lebar dan kuat untuk meremukkan cangkang kepiting dan kerang yang keras.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Bulu dua lapis yang sangat rapat menahan udara hangat di dekat kulit sehingga tubuh tetap kering dan hangat saat lama berendam. '
                'Lubang telinga dan hidungnya dapat menutup rapat saat menyelam, kumis panjangnya (vibrissae) mendeteksi getaran mangsa di air keruh, dan jari-jarinya yang lentur sangat ahli menangkap kepiting.'
            ),
            # 17. reproduksi_siklus
            (
                'Pasangan jantan dan betina umumnya setia seumur hidup (monogami) dan dapat berkembang biak hingga dua kali setahun. '
                'Masa kehamilan berlangsung sekitar 60–64 hari dengan 1 hingga 6 ekor anak yang lahir di liang tepi sungai. '
                'Kedua induk bersama kakak-kakaknya bergotong royong merawat anak hingga pandai berenang dan berburu sendiri.'
            ),
            # 18. predator_ancaman
            (
                'Predator alaminya meliputi buaya, ular sanca besar, dan burung pemangsa. '
                'Namun ancaman terbesar penyebab populasinya terus menyusut adalah hilangnya lahan basah dan hutan bakau, pencemaran sungai oleh limbah dan pestisida pertanian, serta maraknya perburuan untuk perdagangan hewan peliharaan ilegal.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Berang-berang Cakar Kecil dalam status Rentan atau Vulnerable (VU) dengan tren populasi menurun tajam akibat rusaknya ekosistem perairan dan maraknya perdagangan daring ilegal sebagai satwa peliharaan. '
                'Perlindungan spesies ini juga diperketat dalam perdagangan internasional (CITES Appendix I).'
            ),
            # 20. peran_ekosistem
            (
                'Sebagai predator utama hewan bercangkang di perairan dangkal, berang-berang membantu mengendalikan populasi kepiting dan keong sawah, sekaligus menjadi indikator kesehatan lingkungan: keberadaan berang-berang menandakan sungai dan lahan basah masih bersih.'
            ),
            # 21. fakta_unik
            (
                '• Ahli meraba dengan tangan: Alih-alih menerkam dengan mulut, mereka meraba lumpur memakai jari mungilnya yang sangat peka untuk menangkap kepiting.\n'
                '• Penggemar batu kerikil: Berang-berang ini sering terlihat bermain juggling batu kecil dengan kedua tangan depannya.\n'
                '• Keluarga kompak: Pejantan aktif membantu membangun sarang, menjaga anak, dan membawakan makanan bagi pasangan serta anak-anaknya.\n'
                '• Indikator sungai sehat: Karena sangat peka terhadap pencemaran air, hadirnya berang-berang menandakan ekosistem perairan yang masih alami.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Sebagai satwa sosial semi-akuatik, berang-berang membutuhkan pemeliharaan dalam pasangan atau kelompok keluarga, kolam air bersih yang cukup luas untuk berenang dan menyelam, daratan kering dengan tempat bersembunyi, serta pengayaan pakan seperti kepiting, ikan, atau kerang tersembunyi agar jari-jari lincahnya tetap aktif.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('berang_berang',))

        riwayat_konservasi_list = [
            ('berang_berang', 1, '2000', 'Lower Risk / Near Threatened', 'Hampir Terancam'),
            ('berang_berang', 2, '2004', 'Near Threatened', 'Hampir Terancam'),
            ('berang_berang', 3, '2008', 'Vulnerable', 'Rentan'),
            ('berang_berang', 4, '2015', 'Vulnerable', 'Rentan'),
            ('berang_berang', 5, '2021', 'Vulnerable', 'Rentan'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('berang_berang',))

        referensi_list = [
            (
                'berang_berang', 'Status Konservasi IUCN',
                'IUCN Red List of Threatened Species', None,
                'Aonyx cinereus (Asian Small-clawed Otter)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'berang_berang', 'Taksonomi Mamalia',
                'Mammal Diversity Database (ASM)', 2025,
                'Aonyx cinereus (Illiger, 1815)',
                'American Society of Mammalogists',
                None, None, None,
                None,
                'https://www.mammaldiversity.org/',
                'Basis Data Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah',
                '2026-11-20'
            ),
            (
                'berang_berang', 'Daftar Koleksi Lokal',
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
        print("Data Berang-berang (berang_berang) dan 3 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Berang-berang: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_berang_berang()
