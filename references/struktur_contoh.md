# Contoh struktur folder TA

```
RAPI/
├── 00_BACA_DULU.md            peta folder ini
├── 00_KONTEKS.md              ringkasan proyek, keputusan, pekerjaan tertunda (opsional)
├── 01_DOKUMEN_RESMI/          SK, lembar persetujuan, formulir kampus, templat
├── 02_NASKAH/                 satu subfolder per versi: v1/, v2/, ... (terbaru ditandai di 00_BACA_DULU)
├── 03_DOKUMEN_TEKNIS/         rancangan sistem, protokol eksperimen (bila ada)
├── 04_REFERENSI/              PDF rujukan yang dikutip, nama berkas diawali nomor/kunci sitasi
├── 05_MASUKAN_DOSEN/          catatan bimbingan, tangkapan layar chat, berkas coretan
├── 06_CATATAN_KAJIAN/         ringkasan paper, log pencarian literatur
├── 07_DATA/                   data mentah dan olahan (pisahkan mentah/olahan)
├── 08_KODE/                   kode program dan skrip
├── 09_ARSIP/                  versi lama dan berkas yang tidak dipakai lagi
│   └── _LOG_SALIN.tsv         asal setiap berkas
└── _PERLU_DICEK/              berkas yang belum jelas tempatnya
```

Sesuaikan: skripsi non-teknik biasanya tidak perlu `03_DOKUMEN_TEKNIS` dan `08_KODE`.

## Templat `00_BACA_DULU.md`

```
# Peta folder <judul TA>

Dirapikan <tanggal>. Folder lama di <path> masih utuh; asal setiap berkas ada di
`09_ARSIP/_LOG_SALIN.tsv`.

## Mulai dari sini
Naskah terbaru: `02_NASKAH/<vN>/<nama berkas>` (<tanggal>).

## Isi folder
| Folder | Isi |
|---|---|
| `01_DOKUMEN_RESMI/` | <…> |

## Yang belum jelas
- `_PERLU_DICEK/<berkas>`: <kenapa>
```

## Tanda versi terbaru

Jangan percaya nama "final". Cek: tanggal ubah, isi (bagian yang paling baru direvisi), jumlah halaman, dan apakah masukan dosen terakhir sudah masuk. Kalau dua berkas sama-sama mungkin terbaru, tanyakan ke pengguna.
