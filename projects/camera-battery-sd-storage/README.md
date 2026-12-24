# Modular Camera Battery & SD Card Storage

**Design direction:** Minimalist rugged  
**Printer:** Creality K2 SE  
**Status:** Enclosure concept + interface fit-test prototype; final enclosure not yet print-ready  
**Revision:** v0.2 — 2026-12-24

## 1. Product brief

Membuat storage portabel untuk baterai dan SD card kamera mirrorless, dengan tampilan compact, kokoh, minimalis, dan cocok untuk perlengkapan fotografi profesional.

Produk menggunakan **Universal Box + Interchangeable Insert System**: casing luar dan tutup memiliki satu antarmuka tetap, sedangkan tatakan dapat diganti sesuai tipe baterai, kapasitas SD card, dan kebutuhan pelanggan.

### Objectives

- Menghindari desain ulang casing setiap ada pesanan tipe kamera berbeda.
- Memisahkan komponen yang dapat dicetak, diganti, dan dikustomisasi.
- Menyediakan akses mudah ke baterai dan kartu, serta proteksi kontak baterai dari benda konduktif.
- Memungkinkan pengembangan varian Sony sebagai awal, kemudian Canon, Fujifilm, Nikon, dan lainnya apabila dimensinya memungkinkan.
- Menjaga konsistensi visual serta efisiensi penggunaan material dan waktu cetak.

## 2. Modular architecture

![Exploded view: universal lid, battery insert, SD card insert and outer box](assets/modular-architecture.svg)

*Ilustrasi konseptual; belum menggambarkan ukuran presisi, detail hinge, latch, atau sambungan final.*

| Part | Fungsi | Strategi |
|---|---|---|
| Outer box | Casing pelindung dan antarmuka insert | Universal, tetap untuk varian kompatibel |
| Lid | Penutup dan retensi isi | Universal, removable/hinged sesuai hasil uji |
| Battery insert | Dudukan baterai sesuai dimensi fisiknya | Terpisah, dapat diganti |
| SD card insert | Dudukan kartu memori | Terpisah, dapat diganti |

Usulan awal: insert menggunakan common mounting interface, seperti guide rail / slide-in atau drop-in dengan retensi mekanis dan akses untuk melepasnya. Mekanisme final dipilih setelah prototipe. Hindari insert longgar saat box dibawa, dan pastikan lid dapat tertutup tanpa menekan perangkat secara berlebihan.

## 3. Alternative product configurations

![Four proposed insert configurations: Hybrid, Battery Focus, Memory Focus, and Memory Only](assets/product-configurations.svg)

| Variant | Battery | Full-size SD card | Intended use |
|---|---:|---:|---|
| Hybrid | 2 | 4 | Daily camera carry; kandidat konfigurasi pertama |
| Battery Focus | 4 | 0 | Sesi foto/video lebih panjang |
| Memory Focus | 1 | 8 | Lebih banyak kartu cadangan |
| Memory Only | 0 | 12 | Penyimpanan kartu khusus |

Kapasitas masih **target ilustratif**, bukan jaminan semua kombinasi muat dalam satu casing. Dimensi semua baterai dan kartu perlu diperiksa; jika diperlukan, tentukan ukuran enclosure S/M/L dengan interface yang konsisten untuk setiap ukuran. Belum ada dukungan microSD, CFexpress, atau kartu lain yang dikonfirmasi.

## 4. Design requirements

| Area | Proposed requirement |
|---|---|
| Visual | Minimalist rugged, rounded corners, proporsi compact, permukaan rapi |
| Lid | Hinged lid dengan mechanical latch sebagai kandidat awal; dapat dievaluasi terhadap opsi lain |
| Outer box | Reusable dan kompatibel dengan interface insert dalam kelas ukuran yang sama |
| Insert | Modular, removable, tidak bergeser berlebihan ketika box ditutup |
| Battery slots | Finger notch, orientasi jelas, kontak terisolasi dari slot lain dan benda konduktif |
| SD card slots | Slot individual, mudah diambil, orientasi jelas, label opsional |
| Branding | Embossed/debossed logo atau teks sebagai opsi personalisasi |
| Printability | Usahakan support-free; komponen dapat dicetak terpisah |
| Material | PLA untuk fit prototype; PETG kandidat produk akhir, dengan parameter dan ketahanan diuji |
| Clearance | Titik awal eksperimen 0.2–0.4 mm per sisi untuk sambungan insert; bukan ukuran final |
| Serviceability | Insert dan komponen penutup dapat diganti tanpa mencetak ulang seluruh box |

Tidak ada klaim waterproof, crushproof, atau ketahanan suhu tertentu sebelum pengujian. Produk ditujukan untuk penyimpanan, bukan untuk charging. Jangan menyimpan baterai rusak atau menggembung di dalamnya.

## 5. Parametric model strategy

Buat satu master model enclosure dan library insert yang dikendalikan parameter.

**Enclosure parameters (mm):**
- Internal length, width, height.
- Wall/base thickness, corner radius, lid clearance.
- Interface pitch, rail height, stop/retention geometry.
- Hinge and latch dimensions.

**Insert parameters (mm):**
- Interface footprint and fit clearance.
- Battery length, width, thickness, corner radius and contact-recess geometry.
- Battery count, slot orientation and finger-notch geometry.
- SD card dimensions, slot count, spacing, insertion depth and extraction clearance.
- Label / personalization text.

Gunakan OpenSCAD atau CAD parametrik setara untuk source model yang mudah direvisi. Simpan STL terpisah untuk setiap printable part, 3MF jika dibutuhkan untuk layout/printing profile, serta STEP apabila workflow CAD yang dipilih mendukungnya. Validasi manifold geometry, orientasi, clearance dan slicer preview sebelum menyerahkan model cetak.

## 6. Development roadmap

| Version | Scope | Exit criteria |
|---|---|---|
| V1 | Universal box dan insert Sony, satu konfigurasi awal | Dimensi terukur, konsep disetujui, fit test berhasil |
| V2 | Modular locking system dan konfigurasi alternatif | Insert dapat dipertukarkan dan tetap tertahan pada penggunaan normal |
| V3 | Insert untuk tipe baterai kamera lain | Fit setiap tipe telah diverifikasi; kompatibilitas enclosure dicatat |
| V4 | Branding dan personalisasi pesanan | Source/exports terdokumentasi dan konfigurasi pelanggan dapat direproduksi |

## 7. Prototype and print validation — Creality K2 SE

1. Identifikasi tipe baterai dan ukur dimensi fisik dengan caliper, termasuk bagian kontak dan bentuk corner.
2. Tentukan kapasitas V1 dan batas ukuran luar yang nyaman dibawa.
3. Buat visual concept dan review sebelum memfinalkan geometry.
4. Modelkan coupon sambungan/slot kecil dengan beberapa clearance (misalnya 0.2, 0.3, 0.4 mm per sisi).
5. Slice di slicer yang kompatibel dengan K2 SE, lalu cek orientasi, support, wall, dan estimasi waktu/material.
6. Cetak test coupon; pilih tolerance berdasarkan hasil aktual untuk filament, printer, dan orientasi tersebut.
7. Cetak insert dan casing prototipe. Gunakan dummy atau baterai yang terawat baik untuk fit check; jangan memaksa perangkat masuk.
8. Uji pemasangan dan pelepasan, akses jari, penutupan dan pengunci, serta retensi isi dengan penanganan normal.
9. Catat hasil, revisi parameter, dan ekspor setiap komponen yang lolos pemeriksaan.

### Acceptance checklist

- [ ] Baterai bertipe jelas, masuk dan keluar tanpa dipaksa.
- [ ] Kontak baterai terproteksi dari benda konduktif.
- [ ] SD card dapat diambil dengan jari dan tidak tertekan berlebihan.
- [ ] Insert mudah diganti namun tidak lepas pada penanganan normal.
- [ ] Lid tertutup dan pengunci berfungsi tanpa mengganggu isi.
- [ ] Semua part sesuai batas build volume dan lolos slicer preview.
- [ ] Toleransi diuji secara fisik; tidak hanya berdasarkan asumsi CAD.
- [ ] Tidak ada tepi tajam atau bagian yang dapat merusak perangkat.
- [ ] Source model dan file hasil ekspor tersedia di repository.

## 8. Open decisions / inputs needed

- [ ] Model baterai Sony: NP-FW50, NP-FZ100, atau lainnya.
- [ ] Jumlah baterai dan SD card yang diinginkan untuk V1.
- [ ] Ukuran fisik baterai, termasuk bentuk dan radius yang relevan; ukur dengan caliper.
- [ ] Batas dimensi atau target ukuran outer box.
- [ ] File atau screenshot desain sebelumnya (jika tersedia).
- [ ] Mekanisme lid, latch, serta interface insert final.
- [ ] Filament, warna, dan branding yang diinginkan.

## 9. Repository workflow

Semua file proyek 3D ini dan revisinya disimpan di repository `dimyferdiana/3d-prints-experimental` dalam folder proyek masing-masing. Struktur yang diusulkan untuk pekerjaan berikutnya:

```
projects/camera-battery-sd-storage/
  README.md
  assets/
    modular-architecture.svg
    product-configurations.svg
    minimalist-rugged-v1.svg
  cad/
    insert-fit-coupon.scad
  exports/
    insert-fit-coupon.stl
    insert-fit-key.stl
  prototypes/
    insert-fit-test.md
```

Source dan export saat ini hanya untuk fit coupon; belum ada CAD enclosure final. Gunakan nama versi dan catat perubahan sebelum setiap iterasi. Repository ini bersifat publik, sehingga hindari memasukkan data pelanggan, nomor seri, atau desain privat tanpa persetujuan.

## 10. Next step

Lakukan test print coupon dan catat hasilnya. Secara paralel, review visual concept V1, konfirmasi tipe baterai Sony serta kapasitas, dan ukur dimensi. Setelah itu modelkan casing dan insert sesungguhnya.


## 11. V0.2 — independent design work

![Minimalist Rugged V1 concept and fit-test geometry](assets/minimalist-rugged-v1.svg)

- [Visual concept](assets/minimalist-rugged-v1.svg): closed/open enclosure styling and removable blank inserts; no fixed box dimensions yet.
- [Fit-test protocol](prototypes/insert-fit-test.md): test 0.20, 0.30, and 0.40 mm XY clearance per side with a straight-sided locating tongue.
- [OpenSCAD source](cad/insert-fit-coupon.scad) and [coupon STL](exports/insert-fit-coupon.stl) / [key STL](exports/insert-fit-key.stl): digitized and checked for closed-edge geometry and correct bounds, not physically tested.

Decision for experiment: use a drop-in locating tongue before committing to rails or a positive locking mechanism. Actual retention, final box footprint, compatibility and production settings remain open.


## 12. Rugged Protective Case V2 — approved branch of design

The separate baseplate and individual dovetail locking concept has been approved. See [V2 design plan and assembly](variants/rugged-protective-v2/README.md), [fit-test instructions](variants/rugged-protective-v2/prototypes/fit-test.md), and prototype exports. V1 remains available. V2 uses individual short rails with drop-in relief and a shared removable rear keeper with captive M3 nuts; no adhesive. Seven prototype STLs have passed basic digital geometry checks, physical testing remains pending. Final battery-specific insert dimensions and outer case are still open.
