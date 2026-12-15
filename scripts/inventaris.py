"""Inventaris folder: path, ukuran, tanggal ubah, SHA-256, dan grup duplikat. Tidak mengubah apa pun.

Pakai:
  python inventaris.py <folder> inventaris.csv [--abaikan .git node_modules]
Kolom 'grup_duplikat' berisi nomor yang sama untuk berkas yang isinya identik.
"""
import argparse, csv, datetime, hashlib, os, sys


def sha256(path, blok=1 << 20):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(blok), b''):
            h.update(b)
    return h.hexdigest()


def kumpulkan(akar, abaikan=()):
    baris = []
    for d, subs, files in os.walk(akar):
        subs[:] = [s for s in subs if s not in abaikan]
        for n in files:
            p = os.path.join(d, n)
            try:
                st = os.stat(p)
                sidik = sha256(p)
            except OSError as e:
                baris.append({'path': os.path.relpath(p, akar), 'ukuran': '', 'diubah': '',
                              'sha256': f'GAGAL: {e}'})
                continue
            baris.append({'path': os.path.relpath(p, akar), 'ukuran': st.st_size,
                          'diubah': datetime.datetime.fromtimestamp(st.st_mtime).strftime('%Y-%m-%d %H:%M'),
                          'sha256': sidik})
    # grup duplikat: hanya sidik yang muncul > 1 kali
    hitung = {}
    for b in baris:
        hitung.setdefault(b['sha256'], []).append(b)
    nomor = 0
    for s, anggota in hitung.items():
        if len(anggota) > 1 and not s.startswith('GAGAL'):
            nomor += 1
            for b in anggota:
                b['grup_duplikat'] = nomor
    for b in baris:
        b.setdefault('grup_duplikat', '')
    return baris, nomor


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('folder')
    ap.add_argument('csv')
    ap.add_argument('--abaikan', nargs='*', default=['.git', 'node_modules', '__pycache__'])
    a = ap.parse_args()
    baris, grup = kumpulkan(a.folder, set(a.abaikan))
    with open(a.csv, 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.DictWriter(f, fieldnames=['path', 'ukuran', 'diubah', 'sha256', 'grup_duplikat'])
        w.writeheader()
        w.writerows(sorted(baris, key=lambda b: b['path']))
    print(f'{len(baris)} berkas, {grup} grup duplikat -> {a.csv}')


if __name__ == '__main__':
    if len(sys.argv) == 1:  # uji diri
        import tempfile
        t = tempfile.mkdtemp()
        for nama, isi in [('a.txt', 'x'), ('b.txt', 'x'), ('c.txt', 'y')]:
            open(os.path.join(t, nama), 'w').write(isi)
        baris, grup = kumpulkan(t)
        assert len(baris) == 3 and grup == 1
        dup = {b['path'] for b in baris if b['grup_duplikat']}
        assert dup == {'a.txt', 'b.txt'}
        print('uji diri ok')
    else:
        main()
