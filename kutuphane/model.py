
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from . import cekirdek


@dataclass
class Uye:
    uye_id: str
    ad: str


@dataclass
class Kitap:
    kitap_id: str
    baslik: str


@dataclass
class Odunc:
    odunc_id: str
    uye_id: str
    kitap_id: str
    alis_tarihi: date

    def gecikme(self, bugun: date) -> int:
        """Bu kaydın gecikme günü."""
        return cekirdek.gecikme_gunu(self.alis_tarihi, bugun)

    def ceza(self, bugun: date) -> Decimal:
        """Bu kaydın cezası."""
        return cekirdek.ceza_hesapla(self.gecikme(bugun))
