
import csv
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from .model import Kitap, Odunc, Uye


class VeriHatasi(Exception):
    """Dosya yok ya da başlıklar hatalı."""


@dataclass
class Veri:
    """Okunan kayıtlar ve atlanan satır sayısı."""

    uyeler: list[Uye]
    kitaplar: list[Kitap]
    oduncler: list[Odunc]
    atlanan: int


def _satirlar(yol: Path, basliklar: list[str]) -> list[dict[str, str]]:
    """CSV satırlarını okur; dosya yoksa ya da başlık yanlışsa VeriHatasi verir."""
    try:
        with open(yol, newline="", encoding="utf-8") as dosya:
            okuyucu = csv.DictReader(dosya)
            if not set(basliklar) <= set(okuyucu.fieldnames or []):
                raise VeriHatasi(f"{yol.name}: başlıklar hatalı, beklenen: {', '.join(basliklar)}")
            return list(okuyucu)
    except FileNotFoundError:
        raise VeriHatasi(f"Dosya bulunamadı: {yol}") from None


def _al(satir: dict[str, str], alan: str) -> str:
    """Alanı temizleyip döndürür; boşsa ValueError verir."""
    deger = (satir.get(alan) or "").strip()
    if not deger:
        raise ValueError(f"{alan} boş")
    return deger


def yukle(klasor: Path) -> Veri:
    """Klasördeki üç CSV dosyasını okur; bozuk satırları atlayıp sayar."""
    veri = Veri([], [], [], 0)
    for s in _satirlar(klasor / "uyeler.csv", ["uye_id", "ad"]):
        try:
            veri.uyeler.append(Uye(_al(s, "uye_id"), _al(s, "ad")))
        except ValueError:
            veri.atlanan += 1
    for s in _satirlar(klasor / "kitaplar.csv", ["kitap_id", "baslik"]):
        try:
            veri.kitaplar.append(Kitap(_al(s, "kitap_id"), _al(s, "baslik")))
        except ValueError:
            veri.atlanan += 1
    for s in _satirlar(klasor / "oduncler.csv", ["odunc_id", "uye_id", "kitap_id", "alis_tarihi"]):
        try:
            tarih = date.fromisoformat(_al(s, "alis_tarihi"))
            veri.oduncler.append(Odunc(_al(s, "odunc_id"), _al(s, "uye_id"), _al(s, "kitap_id"), tarih))
        except ValueError:
            veri.atlanan += 1
    return veri
