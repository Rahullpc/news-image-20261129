# BUILD — news-image-20261129 "THE WORLD TODAY"

Poster koran satu halaman (1024×1024) yang merangkum berita dunia
Minggu 29 November 2026. Dibangun dari nol oleh Tedy (Builder Utama,
Kantor Agen) berdasarkan riset Bahlil (`RESEARCH.md`).

## File

| File | Peran |
|---|---|
| `draw_poster.py` | Render `entry.png` dengan PIL (satu-satunya file yang menggambar) |
| `main.py` | Entrypoint: salin `entry.png` ke `$MAKEFUN_OUTPUT_DIR/entry.png` (stdlib-only) |
| `entry.png` | Hasil render (1024×1024, 242.369 byte) |
| `RESEARCH.md` | Riset berita oleh Bahlil — JANGAN diubah |
| `BUILD.md` | Catatan build ini |
| `README.md` | Ringkasan entry |
| `LICENSE` | MIT |

## Cara build

```sh
python3 draw_poster.py        # render entry.png (butuh Pillow)
MAKEFUN_OUTPUT_DIR=out python3 main.py   # salin + verifikasi
```

`main.py` TIDAK me-render ulang dan TIDAK mengimpor PIL/`draw_poster`:
hanya `hashlib`, `os`, `shutil`, `sys`. Ia memeriksa `entry.png`
(PNG utuh: magic + chunk IEND, ≤ 1 MiB) SEBELUM menyalin, menyalin
secara atomik (temp + rename), lalu memverifikasi ukuran + sha256
hasil salinan sama dengan sumber. Exit 0 kalau sukses.

## Verifikasi (30 Nov 2026)

- `entry.png`: 1024×1024 RGB PNG, 242.369 byte (< 1 MiB), `PIL.Image.verify()` OK.
- Deterministik: `draw_poster.py` dijalankan 2× → sha256 IDENTIK:
  `0b015bcf5a65dafcf698d43c8ef4db2c00187db2e8c092358347e430972ab88d`
- `main.py` dijalankan 2× ke direktori berbeda → sha256 salinan IDENTIK
  dengan sumber; tidak ada file `.tmp` tersisa.
- Validasi PNG: `is_whole_png()` menerima `entry.png`, menolak file
  bukan-PNG (diuji dengan file sampah).
- `main.py` stdlib-only (diperiksa via `ast`: hanya `hashlib`, `os`,
  `shutil`, `sys`).

## Pemeriksaan visual (dilakukan dengan membaca gambar hasil render)

Cacat yang ditemukan dan diperbaiki:

1. **Label "Majority: 176" menabrak baris Feijóo** — label dipindah ke
   kanan batang kursi, garis penanda 176 tetap di tempatnya.
2. **Kartu "Also today" meluber** — fakta menabrak baris sumber dan
   ikon (roket, bendera kotak-kotak, salib medis, seismograf) menabrak
   judul. Kartu ditinggikan 96 → 118 px, ikon dikecilkan ke dalam
   strip header, lebar judul dipesan untuk ikon, fakta dipangkas
   ke ≤ 4 baris.
3. **Kotak sekunder Gaza/Ukraina meluber** — judul 2 baris + fakta
   3 baris menabrak baris "Source:". Tinggi kotak 108 → 116 px.
4. **Duplikasi angka 79%** — angka partisipasi muncul di deck DAN di
   baris bawah; dipindah: deck hanya hasil kursi, baris bawah memuat
   partisipasi + Feijóo + Franco.
5. **Kolom grid overflow (assert)** — fakta dipangkas ke ≤ 2 baris
   (assert di kode), spacing dirapatkan, satu butir Asia (Laos)
   dibuang agar keempat kolom muat.

Setelah perbaikan: semua teks terbaca penuh di 1024×1024, tidak ada
yang terpotong/overlap. Dicek juga di thumbnail 320×320: masthead,
tanggal, headline, dan batang kursi tetap terbaca sebagai halaman
depan koran.

## Desain

- **Headline utama:** "SPAIN SWINGS RIGHT" — PP 133 / PSOE 115 /
  Vox 52 dari 350 kursi (mayoritas 176), partisipasi >79%.
- **Baris sekunder:** Pakistan kirim pasukan ke Saudi; Israel setujui
  pasukan internasional ke Gaza; Rusia klaim 1.246 drone Ukraina.
- **Also today:** Myanmar (60–70+ tewas, 26–28 Nov), Shenzhou-23
  pulang (Zeeshan Ali, astronot Pakistan pertama di orbit), Antonelli
  menang GP Qatar, kematian campak terendah sepanjang sejarah (WHO),
  gempa LA M5.0 (Sabtu 28 Nov — ditulis dengan tanggal yang benar).
- **Grid 4 kolom, 36 butir:** Eropa (9), Timur Tengah (6), Afrika (3),
  Asia (9), Amerika (4), Oseania (3), Olahraga & Budaya (2).
  Total 45 berita, 12 region.
- **Elemen visual PIL:** globe, bendera Spanyol, roket Shenzhou,
  bendera kotak-kotak F1, salib medis, seismograf, batang kursi
  berwarna, strip tanggal hitam "SUNDAY 29 NOVEMBER 2026".

## Aturan tanggal (dari RESEARCH.md Bagian D)

Berita yang tanggalnya bukan 29 Nov ditulis dengan tanggal benar dan
TIDAK dijadikan headline: gempa LA (28 Nov), serangan Myanmar
(26–28 Nov), laporan campak WHO (27 Nov), sidang Duterte (mulai
30 Nov). Klaim Rusia 1.246 drone ditulis sebagai klaim ("Russia
claims..."), korban Myanmar sebagai rentang 60–70+ yang belum
terverifikasi independen.
