"""Çekirdek ve veri katmanı testleri."""

from datetime import date
from decimal import Decimal
from pathlib import Path

import pytest

from kutuphane.cekirdek import ceza_hesapla, gecikme_gunu
from kutuphane.veri import VeriHatasi, yukle

BUGUN = date(2025, 3, 20)


@pytest.mark.parametrize(
    ("alis", "beklenen"),
    [
        (date(2025, 3, 20), 0),
        (date(2025, 3, 6), 0),
        (date(2025, 3, 5), 1),
        (date(2025, 2, 20), 14),
    ],
)
def test_gecikme_gunu(alis: date, beklenen: int) -> None:
    """Limit içinde 0, aşınca fark döner."""
    assert gecikme_gunu(alis, BUGUN) == beklenen


@pytest.mark.parametrize(("gun", "beklenen"), [(0, "0.00"), (1, "2.50"), (14, "35.00")])
def test_ceza_hesapla(gun: int, beklenen: str) -> None:
    """Ceza Decimal ve iki ondalıklıdır."""
    ceza = ceza_hesapla(gun)
    assert isinstance(ceza, Decimal)
    assert str(ceza) == beklenen


def test_negatif_gun_hata_verir() -> None:
    """Negatif gecikme ValueError üretir."""
    with pytest.raises(ValueError):
        ceza_hesapla(-1)


def test_veri_yukle_ve_eksik_dosya(tmp_path: Path) -> None:
    """Örnek veride 3 satır atlanır; boş klasörde VeriHatasi çıkar."""
    veri = yukle(Path(__file__).resolve().parent.parent / "data")
    assert veri.atlanan == 3
    with pytest.raises(VeriHatasi):
        yukle(tmp_path)
