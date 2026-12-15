---
name: astronot-beresinfolder
description: Ngeberesin folder skripsi/TA/kuliah yang berantakan tanpa ngehapus apa pun: inventaris isi, cari duplikat, usulin struktur bernomor, salin (bukan pindah) ke struktur baru dengan log, arsipkan yang lama, dan bikin peta folder. Pakai kalau pengguna bilang "folderku berantakan", "rapikan folder TA", "beresin file skripsi", "cari file dobel", "bikin peta folder", atau bingung versi mana yang terbaru.
---

# astronot-beresinfolder 🚀🧹

Folder TA biasanya penuh `final.docx`, `final_revisi.docx`, `final_FIX_banget.docx`. Skill ini ngeberesin itu dengan satu prinsip: **nggak ada yang dihapus atau dipindah tanpa izin.** Yang dilakukan adalah menyalin ke struktur baru yang rapi, mencatat asal tiap berkas, dan membiarkan folder lama utuh sampai pengguna sendiri yakin.

## Alurnya

1. **Tanya batasnya dulu.** Folder mana yang mau diberesin, folder mana yang jangan disentuh, dan di mana struktur baru dibuat (sebaiknya folder baru di sebelahnya, misalnya `RAPI/`).
2. **Inventaris.** Jalankan `python scripts/inventaris.py <folder> inventaris.csv`. Hasilnya daftar semua berkas (path, ukuran, tanggal ubah, sidik SHA-256) dan grup duplikat (isi sama persis walau nama beda).
3. **Baca dan kelompokkan.** Dari inventaris dan isi berkas penting, kelompokkan: dokumen resmi, naskah per versi, rujukan PDF, data, kode, masukan dosen, catatan, arsip. Cari versi terbaru dari tanggal ubah *dan* isinya (jangan cuma dari nama "final").
4. **Usulin struktur bernomor** (contoh di `references/struktur_contoh.md`) dan tunjukkan ke pengguna sebelum apa pun disalin. Jelaskan berkas mana masuk ke mana, mana yang dianggap terbaru, dan mana yang masuk arsip.
5. **Tulis rencana salin** `rencana_salin.tsv` (kolom: `asal`, `tujuan`, `catatan`). Satu baris per berkas.
6. **Coba dulu (dry-run):** `python scripts/salin_rencana.py rencana_salin.tsv`. Ini cuma menampilkan apa yang akan disalin, bentrok nama, dan berkas asal yang hilang.
7. **Jalankan setelah pengguna setuju:** `python scripts/salin_rencana.py rencana_salin.tsv --jalankan`. Berkas disalin (bukan dipindah), tujuan yang sudah ada tidak ditimpa, dan semua tercatat di `_LOG_SALIN.tsv` di folder tujuan.
8. **Bikin peta folder** `00_BACA_DULU.md` di struktur baru: isi tiap folder dalam satu kalimat, berkas terbaru tiap jenis, dan di mana asal-usul berkas dicatat. Templat di `references/struktur_contoh.md`.
9. **Serahkan keputusan hapus ke pengguna.** Bilang terus terang bahwa folder lama masih utuh dan boleh dia hapus sendiri kalau sudah yakin.

## Aturan main

- **Jangan pernah menghapus, memindah, atau menimpa** tanpa izin eksplisit untuk tindakan itu. Duplikat ditandai, bukan dibuang.
- Jangan sentuh folder yang dikecualikan pengguna, folder sistem, atau folder sinkronisasi cloud yang sedang berjalan tanpa bertanya.
- Hati-hati dengan path berspasi dan nama berkas aneh; selalu kutip path.
- Berkas yang mungkin rahasia (kata sandi, kunci API, data pribadi responden) disebutkan ke pengguna, jangan disalin ke tempat yang dibagikan.
- Kalau ragu sebuah berkas masuk mana, taruh di `_PERLU_DICEK/` dan tanyakan.

## Isi skill

- `references/struktur_contoh.md`: contoh struktur bernomor dan templat `00_BACA_DULU.md`.
- `scripts/inventaris.py`: daftar berkas, ukuran, tanggal, SHA-256, dan grup duplikat ke CSV.
- `scripts/salin_rencana.py`: salin sesuai rencana TSV, dry-run bawaan, tidak menimpa, dengan log.
