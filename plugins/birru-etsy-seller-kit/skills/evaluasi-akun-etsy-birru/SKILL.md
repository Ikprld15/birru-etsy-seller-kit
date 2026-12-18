---
name: evaluasi-akun-etsy-birru
description: "Gunakan saat studio atau unit Birru Creative Ecosystem ingin membuat atau memperbarui halaman Evaluasi akun Etsy Birru: review akun dari screenshot Shop Manager, laporan evaluasi, tab SEO (judul, tag, alt text), tab CSing, dan metode evaluasi, dengan tampilan ala Tracker Ecosystem. Pemicu: \"evaluasi akun etsy birru\", \"halaman evaluasi birru\", \"buat halaman evaluasi etsy birru\", \"update halaman evaluasi birru\"."
---

# Evaluasi Akun Etsy Birru

Skill ini membuat halaman **Evaluasi akun Etsy Birru** di akun Claude milik pengguna sendiri. Isi dan cara kerja halaman sama dengan halaman Evaluasi akun Etsy dari plugin etsy-seller-kit karya Arunika Studio. Yang berbeda adalah tampilannya: branding Birru Creative Ecosystem dengan layout seperti Tracker Ecosystem (sidebar gelap di kiri, topbar, kartu berwarna gelap, warna utama #5B6EF5, font Plus Jakarta Sans, serta tombol tema terang/gelap).

Halaman berisi:

- **Review akun:** pengguna mengunggah screenshot Shop Manager, Claude membaca angkanya, lalu pengguna mengisi Payment account secara manual.
- **Laporan:** aturan evaluasi diterapkan ke data itu. Hasilnya status per area, 3 temuan terpenting, kandidat perbaikan SEO, dan kalender aksi.
- **SEO:** membuat judul, tag, dan alt text dari keterangan produk, memakai skill judul-etsy-birru, tag-etsy-birru, dan alt-text-etsy-birru di plugin ini.
- **CSing:** membalas chat client memakai skill cs-etsy-birru di plugin ini.
- **Metode:** penjelasan cara berpikir evaluasi dan metode SEO.

Setiap pengguna (admin atau koordinator studio/unit Birru) membuat halamannya sendiri. Jangan membagikan link halaman milik orang lain, karena data yang diunggah tersimpan di browser pemilik halaman. Satu halaman dipakai untuk satu akun Etsy supaya data antarunit tidak tercampur. Apabila pengguna memegang lebih dari satu akun, sarankan membuat halaman terpisah per akun.

Ajak bicara pengguna dalam bahasanya (biasanya Indonesia).

## Langkah 1: Cari kurs hari ini

Cari kurs 1 USD ke Rupiah hari ini dengan pencarian web. Ambil angka bulat (misalnya 18400) dan tanggalnya. Kurs ini dipakai untuk menghitung total order berjalan dalam Rupiah. Pengguna tetap bisa mengubahnya di halaman.

Kalau pencarian web tidak tersedia, tanyakan kurs ke pengguna, atau pakai perkiraan terakhir yang kamu tahu dan sebutkan bahwa angkanya perlu dicek.

## Langkah 2: Rakit halaman

Jalankan script build dari folder skill ini:

```bash
python3 <folder skill ini>/scripts/build.py --kurs 18400 --tanggal "12 Desember 2026" --out <folder kerja>/evaluasi-akun-etsy-birru
```

Script mengisi kurs, memasukkan isi skill judul, tag, alt text, dan CS dari plugin ini, lalu menyalin gambar contoh. Hasilnya `index.html` dan folder `contoh/`, dengan daftar file di output script.

Jangan mengubah isi `index.html` dengan tangan. Perubahan tampilan dilakukan di `assets/template.html`.

## Langkah 3: Terbitkan sebagai artifact

Kalau alat Artifact Claude tersedia (misalnya `publish_files` dan `declare_capabilities`):

1. **Halaman baru:** terbitkan semua file dari output script dengan `publish_files`. Pakai path yang sama dengan output (`index.html`, `contoh/01-dashboard.jpg`, dan seterusnya), judul **Evaluasi akun Etsy Birru**, dan ikon `chart`.
2. Setelah terbit, panggil `declare_capabilities` dengan `{"sample":{"images":true},"downloads":true}`. Tanpa `sample`, fitur baca screenshot, tab SEO, dan tab CSing tidak bisa memanggil Claude. Tanpa `downloads`, tombol Unduh laporan PDF tidak bisa menyimpan file.
3. **Memperbarui halaman lama:** kalau pengguna sudah punya halaman Evaluasi akun Etsy Birru (cari dengan `list_artifacts` berdasarkan judul), terbitkan ulang ke slug yang sama dengan `base_version` terbaru dan mode `patch`. Data pengguna tetap tersimpan karena alamat halamannya sama. Jangan menimpa halaman berjudul "Evaluasi akun Etsy" (versi asli etsy-seller-kit) kecuali pengguna memintanya.

Kalau alat Artifact tidak tersedia (misalnya di Claude Code tanpa koneksi artifact), kirim `index.html` sebagai file dan jelaskan bahwa baca screenshot, SEO, dan CSing hanya berjalan kalau halaman dibuka sebagai artifact di Claude.

## Langkah 4: Sampaikan ke pengguna

Singkat saja:

- Halamannya sudah jadi dan hanya bisa dibuka oleh pengguna sendiri.
- Mulai dari menu **Review akun** di sidebar: unggah screenshot sesuai contoh di setiap kotak, lalu isi Payment account secara manual. Payment account sengaja tidak diunggah supaya data rekening aman.
- Menu **SEO** dan **CSing** bisa langsung dipakai.
- Setelah evaluasi, tab **Laporan** punya tombol **Unduh laporan PDF** (A4, berkop Birru Creative Ecosystem, bernomor halaman).
- Tombol di pojok kanan atas mengganti tema terang atau gelap.
- Saat pertama kali memakai fitur yang memanggil Claude, halaman akan meminta izin. Pengguna perlu menyetujuinya.
- Kalau plugin diperbarui, pengguna cukup meminta "update halaman evaluasi birru" supaya halamannya memakai versi terbaru.

## Catatan pemeliharaan

Keempat skill judul-etsy-birru, tag-etsy-birru, alt-text-etsy-birru, dan cs-etsy-birru diturunkan dari etsy-seller-kit versi 2.5.4 karya Arunika Studio. Apabila salah satu skill itu diubah, jalankan ulang script build supaya tab SEO dan CSing di halaman ikut memakai versi terbaru, lalu naikkan versi plugin.
