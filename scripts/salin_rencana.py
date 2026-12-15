"""Salin berkas sesuai rencana TSV. Bawaan: dry-run (tidak menyalin apa pun).

rencana_salin.tsv (berkepala, dipisah tab):
  asal<TAB>tujuan<TAB>catatan
Pakai:
  python salin_rencana.py rencana_salin.tsv              # cuma menampilkan rencana
  python salin_rencana.py rencana_salin.tsv --jalankan   # menyalin
Aturan: berkas asal tidak pernah dipindah atau dihapus; tujuan yang sudah ada TIDAK ditimpa
(dilaporkan sebagai bentrok); log ditulis ke _LOG_SALIN.tsv di folder akar tujuan
(--log untuk mengganti).
"""
import argparse, csv, datetime, os, shutil, sys


def baca_rencana(path):
    with open(path, encoding='utf-8-sig', newline='') as f:
        return [r for r in csv.DictReader(f, delimiter='\t') if r.get('asal')]


def periksa(rencana):
    """Kembalikan (bisa, masalah). masalah: list (jenis, asal, tujuan)."""
    bisa, masalah, dipakai = [], [], set()
    for r in rencana:
        asal, tujuan = r['asal'], r['tujuan']
        if not os.path.isfile(asal):
            masalah.append(('asal tidak ada', asal, tujuan))
        elif os.path.exists(tujuan):
            masalah.append(('tujuan sudah ada', asal, tujuan))
        elif os.path.normcase(os.path.abspath(tujuan)) in dipakai:
            masalah.append(('tujuan dobel di rencana', asal, tujuan))
        else:
            dipakai.add(os.path.normcase(os.path.abspath(tujuan)))
            bisa.append(r)
    return bisa, masalah


def salin(bisa, log_path):
    baru = not os.path.exists(log_path)
    os.makedirs(os.path.dirname(os.path.abspath(log_path)), exist_ok=True)
    with open(log_path, 'a', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t')
        if baru:
            w.writerow(['waktu', 'asal', 'tujuan', 'catatan'])
        for r in bisa:
            os.makedirs(os.path.dirname(os.path.abspath(r['tujuan'])), exist_ok=True)
            shutil.copy2(r['asal'], r['tujuan'])
            w.writerow([datetime.datetime.now().isoformat(timespec='seconds'), r['asal'], r['tujuan'], r.get('catatan', '')])


def akar_tujuan(rencana):
    return os.path.commonpath([os.path.dirname(os.path.abspath(r['tujuan'])) for r in rencana])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('rencana')
    ap.add_argument('--jalankan', action='store_true')
    ap.add_argument('--log')
    a = ap.parse_args()
    rencana = baca_rencana(a.rencana)
    if not rencana:
        sys.exit('rencana kosong')
    bisa, masalah = periksa(rencana)
    for r in bisa:
        print('SALIN', r['asal'], '->', r['tujuan'])
    for jenis, asal, tujuan in masalah:
        print('LEWATI', jenis, ':', asal, '->', tujuan)
    print(f'{len(bisa)} akan disalin, {len(masalah)} dilewati')
    if not a.jalankan:
        print('dry-run: belum ada yang disalin. Tambah --jalankan kalau sudah yakin.')
        return
    log = a.log or os.path.join(akar_tujuan(rencana), '_LOG_SALIN.tsv')
    salin(bisa, log)
    print('selesai, log:', log)


if __name__ == '__main__':
    if len(sys.argv) == 1:  # uji diri
        import tempfile
        t = tempfile.mkdtemp()
        src = os.path.join(t, 'lama'); os.makedirs(src)
        open(os.path.join(src, 'a.txt'), 'w').write('a')
        open(os.path.join(src, 'b.txt'), 'w').write('b')
        dst = os.path.join(t, 'rapi')
        os.makedirs(os.path.join(dst, 'x'))
        open(os.path.join(dst, 'x', 'b.txt'), 'w').write('sudah ada')
        r = [{'asal': os.path.join(src, 'a.txt'), 'tujuan': os.path.join(dst, 'x', 'a.txt')},
             {'asal': os.path.join(src, 'b.txt'), 'tujuan': os.path.join(dst, 'x', 'b.txt')},
             {'asal': os.path.join(src, 'zzz.txt'), 'tujuan': os.path.join(dst, 'x', 'z.txt')}]
        bisa, masalah = periksa(r)
        assert len(bisa) == 1 and {m[0] for m in masalah} == {'tujuan sudah ada', 'asal tidak ada'}
        salin(bisa, os.path.join(dst, '_LOG_SALIN.tsv'))
        assert open(os.path.join(dst, 'x', 'a.txt')).read() == 'a'
        assert open(os.path.join(dst, 'x', 'b.txt')).read() == 'sudah ada'  # tidak ditimpa
        assert os.path.exists(os.path.join(src, 'a.txt'))  # asal tetap ada
        print('uji diri ok')
    else:
        main()
