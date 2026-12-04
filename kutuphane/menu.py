

from datetime import date
from pathlib import Path

from . import rapor
from .veri import Veri

MENU = """
1) Geciken kitaplar
2) Üye cezası
3) JSON rapor yaz
0) Çıkış"""


def calistir(veri: Veri, bugun: date) -> None:
    while True:
        print(MENU)
        secim = input("Seçim: ").strip()
        if secim == "1":
            print(rapor.gecikenler_metni(veri, bugun))
        elif secim == "2":
            try:
                print(rapor.ceza_metni(veri, input("Üye no: ").strip(), bugun))
            except ValueError as hata:
                print(hata)
        elif secim == "3":
            yol = input("Dosya adı [rapor.json]: ").strip() or "rapor.json"
            try:
                rapor.json_yaz(veri, bugun, Path(yol))
                print(f"Yazıldı: {yol}")
            except OSError as hata:
                print(f"Yazılamadı: {hata}")
        elif secim == "0":
            return
        else:
            print("Geçersiz seçim.")
