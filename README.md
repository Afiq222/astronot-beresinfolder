# astronot-beresinfolder 🚀🧹

Skill [Claude Code](https://docs.claude.com/en/docs/claude-code) buat **ngeberesin folder TA/skripsi/kuliah yang berantakan tanpa ngehapus apa pun**. Yang ada di folder lama disalin ke struktur baru yang rapi, asal tiap berkas dicatat, dan folder lama dibiarkan utuh sampai kamu sendiri yakin.

## Buat apa?

- Folder penuh `final.docx`, `final_revisi.docx`, `final_FIX_banget.docx` dan kamu nggak yakin mana yang terbaru.
- File dobel di mana-mana (unduhan PDF yang sama, salinan dari WA, dll.).
- Mau nyerahin folder ke pembimbing atau ke diri sendiri enam bulan lagi, dan pengen ada peta yang jelas.
- Takut ngerapihin sendiri terus nggak sengaja kehapus.

## Cara kerjanya

```
 folder lama (TIDAK DIUBAH)
        │
        ▼ inventaris.py
 inventaris.csv: path │ ukuran │ tanggal │ SHA-256 │ grup duplikat
        │
        ▼ Claude baca & kelompokkan, kamu setujui
 rencana_salin.tsv: asal │ tujuan │ catatan
        │
        ▼ salin_rencana.py (dry-run dulu, baru --jalankan)
 RAPI/ (struktur bernomor) + _LOG_SALIN.tsv + 00_BACA_DULU.md
```

1. **Batasnya ditanya dulu**: folder mana yang diberesin, mana yang jangan disentuh, struktur baru ditaruh di mana.
2. **Inventaris**: `python scripts/inventaris.py <folder> inventaris.csv`. Tiap berkas dapat sidik SHA-256, jadi file yang isinya sama persis ketahuan walau namanya beda.
3. **Dikelompokkan**: dokumen resmi, naskah per versi, rujukan, data, kode, masukan dosen, catatan, arsip. Versi terbaru ditentukan dari tanggal *dan* isinya, bukan dari kata "final".
4. **Usulan struktur bernomor** ditunjukin ke kamu sebelum apa pun disalin (contoh di `references/struktur_contoh.md`).
5. **Coba dulu**: `python scripts/salin_rencana.py rencana_salin.tsv` cuma nampilin apa yang bakal disalin, bentrok nama, dan berkas yang hilang.
6. **Jalankan** setelah kamu setuju: `--jalankan`. Berkas **disalin, bukan dipindah**; tujuan yang udah ada **nggak ditimpa**; semuanya tercatat di `_LOG_SALIN.tsv`.
7. **Peta folder** `00_BACA_DULU.md`: isi tiap folder, berkas terbaru tiap jenis, dan di mana asal-usul berkas dicatat.
8. **Hapus folder lama?** Itu keputusanmu. Claude nggak pernah ngehapus.

## Contoh ngobrol

- "Folder `D:/Skripsi` berantakan banget, beresin dong. Folder `Pribadi` jangan disentuh."
- "Cariin file dobel di folder referensiku."
- "Bikinin peta folder TA-ku."

## Isi repo

| Berkas | Isi |
|---|---|
| `SKILL.md` | Alur dan aturan main |
| `references/struktur_contoh.md` | Contoh struktur bernomor, templat `00_BACA_DULU.md`, cara nentuin versi terbaru |
| `scripts/inventaris.py` | Daftar berkas + SHA-256 + grup duplikat ke CSV (cuma baca) |
| `scripts/salin_rencana.py` | Salin sesuai rencana: dry-run bawaan, nggak nimpa, ada log |

## Pasang

```
git clone https://github.com/Afiq222/astronot-beresinfolder "$HOME/.claude/skills/astronot-beresinfolder"
```

Cukup Python 3. Uji skrip: jalankan `python scripts/inventaris.py` dan `python scripts/salin_rencana.py` tanpa argumen.

## Batasan

- Berkas yang mungkin rahasia (kata sandi, data responden) cuma disebutkan, nggak disalin ke tempat yang mau dibagikan.
- Folder yang lagi disinkronkan cloud (OneDrive/Google Drive) sebaiknya dijeda dulu sinkronnya.

---

## 🚀 Seri astronot

| Skill | Buat apa |
|---|---|
| [astronot-nulis](https://github.com/Afiq222/astronot-nulis) | Nulis dan revisi naskah per versi, ditelaah dua "penelaah" |
| [astronot-cekkutipan](https://github.com/Afiq222/astronot-cekkutipan) | Cek kutipan terhadap PDF sumber, stabilo buktinya |
| [astronot-nyaripaper](https://github.com/Afiq222/astronot-nyaripaper) | Nyari dan nyatet pencarian literatur secara sistematis |
| [astronot-latiansidang](https://github.com/Afiq222/astronot-latiansidang) | Latian sidang bareng Claude sebagai dosen penguji |
| [astronot-beresinfolder](https://github.com/Afiq222/astronot-beresinfolder) | Beresin folder TA tanpa ngehapus apa pun |

## Lisensi

MIT. Bebas dipakai, diubah, dan dibagikan; lihat berkas `LICENSE`.
