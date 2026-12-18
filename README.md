# Birru Etsy Seller Kit

Plugin Claude untuk seller Etsy produk digital ilustrasi (PFP, VTuber, emote, karakter TTRPG, 3D, sticker, clipart, printable) di lingkungan Birru Creative Ecosystem.

Plugin ini adalah versi Birru dari [etsy-seller-kit](https://github.com/arunikastudio-ui/etsy-seller-kit) karya Arunika Studio, disusun ulang dan dipublikasikan dengan izin Arunika Studio. Lihat [CREDITS.md](CREDITS.md).

## Isi plugin

| Skill | Fungsi | Contoh pemicu |
|---|---|---|
| `judul-etsy-birru` | Menyusun atau memperbaiki judul listing dengan formula 3 blok, bank keyword, dan rotasi antar listing | "judul etsy birru" |
| `tag-etsy-birru` | Menyusun 13 tag per listing dengan rotasi antar listing | "tag etsy birru" |
| `alt-text-etsy-birru` | Menulis 10 alt text berbeda per listing yang memperkuat keyword judul | "alt text etsy birru" |
| `cs-etsy-birru` | Membalas chat client Etsy: membaca gaya client, follow up, upselling halus, cek aturan Messages Etsy | "cs etsy birru" |
| `evaluasi-akun-etsy-birru` | Membuat halaman Evaluasi akun Etsy Birru sebagai artifact Claude | "evaluasi akun etsy birru" |

Pemicu skill memakai kata "birru" supaya tidak bentrok apabila plugin etsy-seller-kit asli juga terpasang.

## Halaman Evaluasi akun Etsy Birru

Halaman ini dibuat di akun Claude milik setiap pengguna dan hanya bisa dibuka oleh pemiliknya sampai dibagikan. Isinya:

1. **Review akun**: unggah screenshot Shop Manager (boleh lebih dari satu per kotak), Claude membaca angkanya, lalu pengguna mengecek dan mengisi Payment account secara manual. Periode Stats bulan ini dan bulan lalu dicek otomatis dan ditukar apabila terbalik.
2. **Laporan**: kesimpulan akun, peta kesehatan per area, tiga prioritas perbaikan, detail per area dengan grafik interaktif, perbaikan SEO, kalender aksi berbentuk checklist, dan tombol Unduh laporan PDF.
3. **SEO**: judul, tag, dan alt text dengan tombol Salin dan hitungan karakter, dibagi per tab.
4. **CSing**: analisis client, rekomendasi, dan dua strategi balasan dalam bentuk bubble chat. Bagian `[[ISI: ...]]` ditandai kuning supaya tidak ikut terkirim.
5. **Metode**: cara berpikir evaluasi akun dan metode SEO.

Tampilannya mengikuti Tracker Ecosystem Birru: sidebar gelap, warna utama #5B6EF5 dengan aksen teal, font Plus Jakarta Sans, serta tema terang dan gelap.

Data yang diunggah tersimpan di browser pemilik halaman. Satu halaman dipakai untuk satu akun Etsy supaya data antarstudio atau antarunit tidak tercampur.

## Pemasangan

### Claude Code

```
/plugin marketplace add <pemilik-repo>/birru-etsy-seller-kit
/plugin install birru-etsy-seller-kit@birru-etsy-seller-kit
```

Ganti `<pemilik-repo>` dengan nama akun atau organisasi GitHub tempat repo ini berada.

### Aplikasi Claude (claude.ai dan desktop)

Unduh folder `plugins/birru-etsy-seller-kit`, kemas isinya menjadi file `.zip` berekstensi `.plugin`, lalu tambahkan lewat pengaturan plugin di aplikasi Claude, apabila organisasimu mengizinkan.

## Cara pakai singkat

- Ketik "evaluasi akun etsy birru" untuk membuat halaman evaluasi. Untuk memperbarui halaman yang sudah ada ke versi plugin terbaru, ketik "update halaman evaluasi birru".
- Ketik "judul etsy birru", "tag etsy birru", atau "alt text etsy birru" beserta keterangan produk untuk SEO listing langsung di chat.
- Tempel chat client lalu ketik "cs etsy birru" untuk mendapat balasan.

## Struktur repo

```
.claude-plugin/marketplace.json        Katalog marketplace untuk Claude Code
plugins/birru-etsy-seller-kit/
  .claude-plugin/plugin.json           Manifest plugin
  skills/
    judul-etsy-birru/SKILL.md
    tag-etsy-birru/SKILL.md
    alt-text-etsy-birru/SKILL.md
    cs-etsy-birru/SKILL.md
    evaluasi-akun-etsy-birru/
      SKILL.md
      scripts/build.py                 Merakit halaman dari template dan keempat skill di atas
      assets/template.html             Template halaman evaluasi
      assets/contoh/                   Gambar contoh screenshot (angka disamarkan)
```

Halaman evaluasi mengambil isi keempat skill judul, tag, alt text, dan CS secara langsung saat dirakit, jadi perubahan pada skill tersebut otomatis ikut ke tab SEO dan CSing setelah halaman dirakit ulang.

## Riwayat versi

Lihat [CHANGELOG.md](CHANGELOG.md).
