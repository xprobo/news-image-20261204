#!/usr/bin/env python3
"""Entry untuk make.fun news-image-20261204: menyalin poster berita
yang tersimpan di repo ke /output/entry.png, lalu memeriksa hasil
salinannya. Deterministik, tanpa jaringan: berkas yang sama ditulis
setiap kali dijalankan dan ukuran hasil salinan selalu diperiksa.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    want = os.path.getsize(SRC)
    got = os.path.getsize(DST)
    if got != want:
        raise SystemExit("ukuran hasil salinan tidak sama: %s != %s"
                         % (got, want))
    print("entry.png written: %d bytes" % got)


if __name__ == "__main__":
    main()
