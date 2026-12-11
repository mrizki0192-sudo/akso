"""Modul tugas proyek SO. Fungsi di file ini di-import oleh process worker."""
import hashlib
import random
import urllib.request


# ================= W1: unduh satu file =================
def unduh(i, port):
    """Unduh file ke-i dari server lokal, kembalikan hash SHA-256 isinya."""
    with urllib.request.urlopen(f"http://127.0.0.1:{port}/file/{i}", timeout=60) as resp:
        data = resp.read()
    return hashlib.sha256(data).hexdigest()


# ================= W2: olah satu gambar =================
def buat_gambar(i, seed, sisi):
    """ Gambar RGB sintetis yang deterministik: list baris berisi tuple (r, g, b)."""
    rng = random.Random(seed * 100_003 + i)
    cx, cy = rng.randrange(sisi), rng.randrange(sisi)
    skala = 255 / sisi
    gambar = []
    for y in range(sisi):
        baris = []
        for x in range(sisi):
            v = max(0, 255 - int((abs(x - cx) + abs(y - cy)) * skala))
            baris.append(((v + rng.randrange(48)) % 256,
                          (v // 2 + rng.randrange(48)) % 256,
                          (255 - v + rng.randrange(48)) % 256))
        gambar.append(baris)
    return gambar


def grayscale(gambar):
    """[TODO] Ubah gambar RGB menjadi grayscale (list baris berisi int 0-255).

    Pilih rumusnya sendiri, misalnya rata-rata (r + g + b) / 3 atau luminance
    0.299 r + 0.587 g + 0.114 b, lalu jelaskan pilihan itu di laporan.
    """
    return [[(r + g + b) // 3 for r, g, b in baris] for baris in gambar]


def operasi_tambahan(gray):
    """[TODO] Satu operasi dari menu (blur 3x3, Sobel, median 3x3, ekualisasi histogram, atau usulan sendiri).

    Masukan dan keluaran: list baris berisi int 0-255 dengan ukuran sama.
    """
    h = len(gray)
    w = len(gray[0])
    hasil = []
    for y in range(h):
        y0 = 0 if y == 0 else y - 1
        y2 = h - 1 if y == h - 1 else y + 1
        b0, b1, b2 = gray[y0], gray[y], gray[y2]
        baris = []
        for x in range(w):
            x0 = 0 if x == 0 else x - 1
            x2 = w - 1 if x == w - 1 else x + 1
            total = (
                b0[x0] + b0[x] + b0[x2] +
                b1[x0] + b1[x] + b1[x2] +
                b2[x0] + b2[x] + b2[x2]
            )
            baris.append(total // 9)
        hasil.append(baris)
    return hasil


def threshold(gray, ambang):
    """[TODO] Ubah setiap piksel menjadi 0 atau 255 berdasarkan ambang."""
    return [[255 if v >= ambang else 0 for v in baris] for baris in gray]


def olah_gambar(i, seed, sisi, ambang):
    """[DISEDIAKAN] Pipeline lengkap W2. Mengembalikan hash hasil agar keluaran antarvarian bisa dibandingkan."""
    g = grayscale(buat_gambar(i, seed, sisi))
    g = operasi_tambahan(g)
    biner = threshold(g, ambang)
    return hashlib.sha256(bytes(v for baris in biner for v in baris)).hexdigest()
