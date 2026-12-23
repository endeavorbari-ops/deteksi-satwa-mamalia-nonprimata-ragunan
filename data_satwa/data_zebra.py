# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_zebra():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'zebra',
            'Kuda Zebra',
            "Plains Zebra (Grant's Zebra)",
            'Equus quagga boehmi',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Perissodactyla | Famili: Equidae | Genus: Equus | Spesies: Equus quagga (Subspesies: Equus quagga boehmi)',

            # 6-9: 4 Data ringkasan
            'Padang savana, padang rumput terbuka, hingga hutan terbuka di Afrika Timur dan Selatan.',
            'Herbivora pemakan rumput yang menghabiskan sebagian besar harinya untuk merumput.',
            'Near Threatened (NT) — Hampir Terancam pada tingkat spesies Equus quagga (IUCN Red List, 2016)',
            'Kerabat kuda bertubuh kekar dengan garis belang hitam-putih tegas hingga ke kaki serta surai pendek yang berdiri tegak di leher.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Kuda zebra jenis Zebra Grant ini mudah dikenali dari pola garis belang hitam atau cokelat tua yang tegas di atas warna putih hingga mencapai bagian kaki bawahnya. '
                'Tinggi pundaknya sekitar 1,5 meter dengan berat badan sekitar 350 kg. '
                'Di sepanjang lehernya tumbuh rambut surai pendek yang berdiri tegak mengikuti pola belang tubuhnya.'
            ),
            # 11. habitat_persebaran
            (
                'Zebra dataran berasal dari Afrika bagian timur dan selatan. '
                'Mereka hidup di padang rumput terbuka, savana, semak belukar, hingga hutan terbuka yang dekat dengan sumber air. '
                'Menariknya, spesies ini mampu hidup mulai dari dataran rendah hingga kawasan pegunungan setinggi 4.300 meter di Gunung Kenya.'
            ),
            # 12. pola_hidup
            (
                'Zebra adalah satwa sosial yang hidup berkelompok secara teratur. '
                'Struktur utamanya berupa kelompok keluarga kecil yang dipimpin satu pejantan dewasa bersama beberapa betina dan anak-anaknya (biasanya hingga belasan ekor), serta kelompok terpisah yang berisi para pejantan muda. '
                'Saat rumput melimpah, beberapa kelompok keluarga dapat berkumpul membentuk kawanan besar.'
            ),
            # 13. perilaku_karakter
            (
                'Sebagian besar waktu harian zebra dihabiskan untuk merumput, berjalan bersama kelompok, beristirahat, dan berjaga-jaga mengawasi lingkungan. '
                'Pejantan pemimpin kelompok selalu bersiaga melindungi keluarganya dari bahaya maupun pejantan pesaing. '
                'Bahkan saat musim kemarau berat melanda, zebra tetap menjaga kekompakan kelompoknya sambil bekerja lebih keras mencari rumput.'
            ),
            # 14. komunikasi_sosial
            (
                'Zebra menjaga keakraban antaranggota keluarga dengan cara saling menyapa dan saling membersihkan bulu di bagian leher atau punggung yang sulit dijangkau. '
                'Mereka juga berkomunikasi lewat gerakan tubuh, misalnya merebahkan telinga ke belakang sebagai tanda peringatan atau sikap agresif saat merasa terganggu.'
            ),
            # 15. makanan_strategi
            (
                'Zebra merupakan pemakan rumput sejati. '
                'Mereka aktif merumput sepanjang hari dan mampu menyesuaikan waktu makannya mengikuti musim; ketika kemarau panjang datang, zebra menambah porsi waktu merumputnya demi mencukupi kebutuhan energi.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Belang hitam-putih pada tubuh zebra bukan sekadar hiasan. '
                'Penelitian membuktikan pola kontras tersebut membingungkan penglihatan lalat pengisap darah saat hendak hinggap, sehingga lalat sulit mendarat dan zebra lebih terlindung dari gigitan serta penyakit. '
                'Selain itu, kemampuan mereka menyesuaikan pola makan membuat zebra tangguh menghadapi musim kering.'
            ),
            # 17. reproduksi_siklus
            (
                'Zebra betina mencapai dewasa kelamin pada usia sekitar 2 tahun, sedangkan jantan sekitar 3 tahun. '
                'Dalam sistem perkawinan kelompok keluarga, satu pejantan berkembang biak dengan betina-betina di kelompoknya. '
                'Masa kehamilan berlangsung sekitar 11 bulan dan induk melahirkan satu ekor anak.'
            ),
            # 18. predator_ancaman
            (
                'Di alam liar Afrika, zebra menjadi incaran predator besar savana serta gangguan parasit seperti lalat pengisap darah. '
                'Namun ancaman terbesar yang membuat populasinya terus turun adalah ulah manusia: perburuan untuk daging dan kulit, pembukaan lahan pertanian serta peternakan, dan pemasangan pagar yang memutus jalur jelajah alaminya.'
            ),
            # 19. status_konservasi
            (
                'Pada tingkat spesies (Equus quagga), IUCN Red List (2016) menetapkan status Hampir Terancam atau Near Threatened (NT), sementara subspesies Zebra Grant tidak dinilai terpisah. '
                'Meski populasi globalnya masih lebih dari 500.000 ekor (sekitar 150.000–250.000 dewasa), jumlahnya diperkirakan telah menyusut sekitar 24–25% dalam tiga generasi terakhir sehingga perlindungan kawasan savana dan penghentian perburuan menjadi sangat penting.'
            ),
            # 20. peran_ekosistem
            (
                'Sebagai pemakan rumput berukuran besar di savana Afrika, zebra membantu menjaga tinggi dan keragaman padang rumput serta mendukung rantai makanan alami di ekosistem padang rumput.'
            ),
            # 21. fakta_unik
            (
                '• Pelindung alami dari serangga: Eksperimen ilmiah membuktikan pola belang zebra membuat lalat pengisap darah gagal mendarat dengan mulus di tubuhnya.\n'
                '• Setia pada keluarga di masa sulit: Saat kekeringan parah, zebra tetap mempertahankan ikatan sosial kelompok keluarganya tanpa saling meninggalkan.\n'
                '• Tahan ketinggian ekstrem: Selain di savana panas, zebra dataran mampu hidup hingga ketinggian 4.300 meter di Gunung Kenya.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Karena terbiasa hidup berkelompok dan aktif bergerak di ruang terbuka, zebra membutuhkan kandang lapang untuk berjalan dan merumput, pasokan rumput segar yang memadai, serta hidup bersama kelompok sosialnya agar dapat melakukan perilaku alami seperti saling membersihkan bulu.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('zebra',))

        riwayat_konservasi_list = [
            ('zebra', 1, '1996', 'Lower Risk / Least Concern', 'Risiko Rendah'),
            ('zebra', 2, '2002', 'Least Concern', 'Risiko Rendah'),
            ('zebra', 3, '2008', 'Least Concern', 'Risiko Rendah'),
            ('zebra', 4, '2016', 'Near Threatened', 'Hampir Terancam'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('zebra',))

        referensi_list = [
            (
                'zebra', 'Status Konservasi IUCN & Persebaran',
                'King, S. R. B., & Moehlman, P. D.', 2016,
                'Equus quagga',
                'The IUCN Red List of Threatened Species',
                '2016', None, 'e.T41013A45172424',
                '10.2305/IUCN.UK.2016-2.RLTS.T41013A45172424.en',
                'https://doi.org/10.2305/IUCN.UK.2016-2.RLTS.T41013A45172424.en',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'ciri_fisik, habitat_persebaran, predator_ancaman, status_konservasi, ringkasan_status, fakta_unik',
                '2026-11-20'
            ),
            (
                'zebra', 'Struktur Sosial & Perilaku Harian',
                'de Vos, C., Leslie, A. J., & Ransom, J. I.', 2020,
                'Plains zebra (Equus quagga) behaviour in a restored population reveals seasonal resource limitations',
                'Applied Animal Behaviour Science',
                '224', None, '104936',
                '10.1016/j.applanim.2020.104936',
                'https://doi.org/10.1016/j.applanim.2020.104936',
                'Jurnal Ilmiah Peer-Reviewed',
                'pola_hidup, perilaku_karakter, komunikasi_sosial, makanan_strategi, peran_ekosistem, kesejahteraan_satwa',
                '2026-11-20'
            ),
            (
                'zebra', 'Adaptasi Morfologi Pola Belang',
                'How, M. J., Gonzales, D., Irwin, A., & Caro, T.', 2020,
                'Zebra stripes, tabanid biting flies and the aperture effect',
                'Proceedings of the Royal Society B: Biological Sciences',
                '287', '1933', '20201521',
                '10.1098/rspb.2020.1521',
                'https://doi.org/10.1098/rspb.2020.1521',
                'Jurnal Ilmiah Peer-Reviewed',
                'kemampuan_adaptasi, predator_ancaman, fakta_unik',
                '2026-11-20'
            ),
            (
                'zebra', 'Adaptasi Kekeringan & Komunikasi Sosial',
                'Hex, S. B. S. W., Isbilen, E. S., & Rubenstein, D. I.', 2025,
                'Plains Zebras Prioritize Foraging Without Sacrificing Social Bonds During a Severe Drought',
                'Ecology and Evolution',
                '15', '1', 'e70632',
                '10.1002/ece3.70632',
                'https://doi.org/10.1002/ece3.70632',
                'Jurnal Ilmiah Peer-Reviewed',
                'perilaku_karakter, komunikasi_sosial, makanan_strategi, kemampuan_adaptasi, fakta_unik, kesejahteraan_satwa',
                '2026-11-20'
            ),
            (
                'zebra', 'Observasi Papan Informasi Lapangan',
                'Taman Margasatwa Ragunan', 2026,
                "Papan Informasi Kandang Zebra (Grant's Zebra)",
                'Dokumentasi Lapangan Taman Margasatwa Ragunan',
                None, None, None,
                None,
                None,
                'Institusi Konservasi Lokal (Observasi Lapangan)',
                'ciri_fisik, reproduksi_siklus',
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
        print("Data Kuda Zebra (zebra) dan 5 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Kuda Zebra: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_zebra()
