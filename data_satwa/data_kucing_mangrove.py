# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_kucing_mangrove():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'kucing_mangrove',
            'Kucing Bakau (Kucing Mangrove)',
            'Fishing Cat',
            'Prionailurus viverrinus',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Carnivora | Famili: Felidae | Genus: Prionailurus | Spesies: Prionailurus viverrinus',

            # 6-9: 4 Data ringkasan
            'Hutan mangrove pesisir, rawa-rawa, lahan basah air tawar, dan tepian sungai bervegetasi rapat di Asia Selatan hingga Asia Tenggara (termasuk pesisir Pulau Jawa).',
            'Karnivora semi-akuatik pemangsa utama ikan, kepiting bakau, udang, katak, burung air, serta mamalia pengerat lahan basah.',
            'Vulnerable (VU) — Rentan (IUCN Red List)',
            'Kucing liar bertubuh kekar seukuran dua kali kucing domestik berbulu abu-abu kecokelatan berbintik hitam memanjang, ekor relatif pendek berbelang, serta jari kaki depan agak berselaput.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Kucing Bakau atau Kucing Mangrove (Prionailurus viverrinus) adalah kucing liar berukuran sedang dengan tubuh kekar berotot—sekitar dua kali lebih besar daripada kucing rumah. '
                'Panjang kepala dan tubuhnya berkisar 57–78 cm, ekor relatif pendek sekitar 20–30 cm (kurang dari separuh panjang tubuh), serta bobot mencapai 5–16 kg (jantan lebih besar dari betina). '
                'Bulunya berlapis ganda berwarna abu-abu kecokelatan zaitun dengan corak totol hitam memanjang sejajar badan dan garis-garis gelap dari dahi hingga tengkuk. '
                'Daun telinganya kecil membulat dengan bercak putih di sisi belakang, sementara cakar kaki depannya tidak tertarik penuh ke dalam sarungnya.'
            ),
            # 11. habitat_persebaran
            (
                'Kucing Bakau tersebar terfragmentasi di kawasan lahan basah Asia Selatan (India, Bangladesh, Sri Lanka, Nepal) dan Asia Tenggara (Thailand, Kamboja, Myanmar, serta pesisir Pulau Jawa di Indonesia, termasuk catatan molekuler di Mangrove Wonorejo, Surabaya). '
                'Spesies ini sangat bergantung pada ekosistem hutan mangrove pesisir, rawa alang-alang, sungai berarus tenang, dan daerah muara.'
            ),
            # 12. pola_hidup
            (
                'Satwa ini hidup soliter dan terutama aktif pada senja hingga malam hari (krepuskular–nokturnal). '
                'Pada siang hari, Kucing Bakau beristirahat di rimbunan alang-alang, semak bakau rapat, atau lubang akar pohon dekat perairan, lalu keluar menyusuri tepi air saat gelap untuk berburu.'
            ),
            # 13. perilaku_karakter
            (
                'Berbeda dari mayoritas kucing yang menghindari air, Kucing Bakau adalah perenang dan penyelam yang sangat mahir. '
                'Mereka sering duduk tenang di batu atau akar bakau di tepi air dangkal menunggu ikan melintas, terkadang menepuk permukaan air dengan cakar depannya untuk meniru gerakan serangga sebelum menyambar atau menyelam penuh mengejar mangsa.'
            ),
            # 14. komunikasi_sosial
            (
                'Kucing Bakau menjaga wilayah jelajah di sepanjang koridor perairan menggunakan penandaan bau semprotan urine, gesekan pipi pada ranting bakau, serta garukan cakar. '
                'Vokalisasinya mencakup desisan, geraman rendah, dan suara pendek berulang mirip tawa pelan saat musim kawin.'
            ),
            # 15. makanan_strategi
            (
                'Ikan merupakan sumber makanan utamanya (sekitar 60–75% dari total diet berdasarkan kajian ekologi pakan), dilengkapi kepiting bakau, udang, katak, ular air, burung rawa, dan tikus. '
                'Cakar yang tetap agak menonjol di ujung jari berfungsi seperti pengait alami untuk mencengkeram tubuh ikan yang licin.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Adaptasi semi-akuatik Kucing Bakau sangat menonjol: lapisan bulu bawah yang amat rapat bekerja seperti mantel tahan air agar kulit tetap kering dan hangat saat berenang, selaput tipis di sela jari membantu dayungan di air, dan ekor pendek berotot berfungsi sebagai kemudi saat menyelam.'
            ),
            # 17. reproduksi_siklus
            (
                'Masa kehamilan berlangsung sekitar 63–70 hari dan betina melahirkan 1–4 ekor anak (umumnya 2 ekor) di sarang tersembunyi di tengah semak rawa atau rongga pohon bakau. '
                'Anak Kucing Bakau mulai makan daging pada usia sekitar 2 bulan, belajar berenang dan menangkap ikan bersama induknya, lalu hidup mandiri sekitar usia 10 bulan.'
            ),
            # 18. predator_ancaman
            (
                'Kucing Bakau dewasa memiliki sedikit predator alami di lahan basah selain buaya dan ular sanca besar. '
                'Ancaman paling kritis yang menyebabkan penurunan populasi drastis di Asia Tenggara adalah konversi hutan mangrove dan rawa menjadi tambak, permukiman, serta industri, pencemaran sungai, konflik perburuan balasan dari petambak ikan, dan penangkapan untuk perdagangan satwa ilegal.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Kucing Bakau (Prionailurus viverrinus) dalam status Rentan atau Vulnerable (VU) dengan tren populasi terus menurun tajam terutama di kawasan Asia Tenggara (bahkan sempat berstatus Endangered pada asesmen 2008–2010). '
                'Di Indonesia, spesies ini termasuk satwa dilindungi penuh oleh hukum nasional dan masuk dalam Appendix II CITES.'
            ),
            # 20. peran_ekosistem
            (
                'Sebagai predator puncak khas lahan basah dan ekosistem mangrove, Kucing Bakau berperan menjaga keseimbangan rantai makanan perairan pesisir dengan mengendalikan populasi ikan, krustasea, dan hewan pengerat sekaligus menjadi indikator kesehatan hutan mangrove.'
            ),
            # 21. fakta_unik
            (
                '• Kucing penyelam sejati: Tidak takut air dan sanggup menyelam menyeluruh ke dasar air dangkal untuk menyergap ikan dari bawah.\n'
                '• Punya dua lapis bulu anti-air: Lapisan bulu bagian dalam yang sangat padat mencegah air meresap ke kulit saat berenang lama.\n'
                '• Cakar semi-terbuka: Tidak seperti kucing rumah yang bisa menyembunyikan seluruh cakarnya, ujung cakar Kucing Bakau selalu sedikit terlihat agar mudah menangkap ikan licin.\n'
                '• Terkonfirmasi secara genetik di Jawa: Kajian morfologi dan DNA (Cyt b) tahun 2023 mengonfirmasi keberadaan spesies ini di kawasan Mangrove Wonorejo, Surabaya.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Di kebun binatang, Kucing Bakau wajib memiliki kolam air bersih yang cukup dalam untuk berenang serta pengayaan berburu ikan hidup, rimbunan tanaman air atau semak sebagai tempat bersembunyi di siang hari, area kering yang teduh, dan pakan ikan serta daging segar seimbang.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('kucing_mangrove',))

        riwayat_konservasi_list = [
            ('kucing_mangrove', 1, '1996', 'Lower Risk / Near Threatened', 'Hampir Terancam'),
            ('kucing_mangrove', 2, '2002', 'Vulnerable', 'Rentan'),
            ('kucing_mangrove', 3, '2008', 'Endangered', 'Terancam Kepunahan'),
            ('kucing_mangrove', 4, '2010', 'Endangered', 'Terancam Kepunahan'),
            ('kucing_mangrove', 5, '2016', 'Vulnerable', 'Rentan'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('kucing_mangrove',))

        referensi_list = [
            (
                'kucing_mangrove', 'Status Konservasi IUCN Resmi',
                'Mukherjee, S., Appel, A., Duckworth, J. W., Sanderson, J., Dahal, S., Willcox, D. H. A., et al.', 2016,
                'Prionailurus viverrinus',
                'The IUCN Red List of Threatened Species',
                '2016', None, 'e.T18150A50662615',
                '10.2305/IUCN.UK.2016-2.RLTS.T18150A50662615.en',
                'https://dx.doi.org/10.2305/IUCN.UK.2016-2.RLTS.T18150A50662615.en',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, predator_ancaman, habitat_persebaran, riwayat_konservasi',
                '2026-12-23'
            ),
            (
                'kucing_mangrove', 'Kajian Morfologi & Molekuler di Mangrove Indonesia',
                'Kuntjoro, S., Rahayu, D. A., Budijastuti, W., & Winarsih, W.', 2023,
                'The Vulnerable Fishing Cat Prionailurus viverrinus from Wonorejo Mangroves, Surabaya, Indonesia Based on Morphology and Molecular Data',
                'Jurnal Biodjati',
                '8', '2', '306-315',
                '10.15575/biodjati.v8i2.29425',
                'https://doi.org/10.15575/biodjati.v8i2.29425',
                'Jurnal Ilmiah Nasional Terakreditasi (Peer-Reviewed)',
                'ciri_fisik, habitat_persebaran, fakta_unik',
                '2026-12-23'
            ),
            (
                'kucing_mangrove', 'Ekologi Mangrove & Konservasi Asia Tenggara',
                'Thaung, R., Herranz Muñoz, V., Holden, J., Willcox, D., & Souter, N. J.', 2018,
                "The Vulnerable fishing cat Prionailurus viverrinus and other globally threatened species in Cambodia's coastal mangroves",
                'Oryx',
                '52', '4', '636-640',
                '10.1017/S0030605317001491',
                'https://doi.org/10.1017/S0030605317001491',
                'Jurnal Ilmiah Internasional (Peer-Reviewed)',
                'habitat_persebaran, predator_ancaman, status_konservasi',
                '2026-12-23'
            ),
            (
                'kucing_mangrove', 'Status Populasi & Ancaman di Asia Tenggara',
                'Chutipong, W., Kamjing, A., Klinsawat, W., Ngoprasert, D., Phosri, K., Sukumal, N., Wongtung, P., & Tantipisanuh, N.', 2019,
                'An update on the status of Fishing Cat Prionailurus viverrinus Bennett, 1833 (Carnivora: Felidae) in Thailand',
                'Journal of Threatened Taxa',
                '11', '4', '13459-13469',
                '10.11609/jott.4557.11.4.13459-13469',
                'https://doi.org/10.11609/jott.4557.11.4.13459-13469',
                'Jurnal Ilmiah Internasional (Peer-Reviewed)',
                'status_konservasi, predator_ancaman',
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
        print("Data Kucing Bakau (kucing_mangrove) dan 4 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Kucing Bakau: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_kucing_mangrove()
