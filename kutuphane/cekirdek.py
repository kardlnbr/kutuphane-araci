
from datetime import date
from decimal import Decimal

GUN_LIMITI = 14
GUNLUK_CEZA = Decimal("2.50")


def gecikme_gunu(alis: date, bugun: date) -> int:
    """Limiti aşan gün sayısını döndürür (en az 0)."""
    return max(0, (bugun - alis).days - GUN_LIMITI)


def ceza_hesapla(gun: int) -> Decimal:
    if gun < 0:
        raise ValueError("Gecikme günü negatif olamaz.")
    return (gun * GUNLUK_CEZA).quantize(Decimal("0.01"))
