
import json
from datetime import date
from decimal import Decimal
from pathlib import Path

from .model import Odunc
from .veri import Veri


def _geciken(veri: Veri, bugun: date) -> list[Odunc]:
    """Gecikmiş kayıtları döndürsün."""
    return [o for o in veri.oduncler if o.gecikme(bugun) > 0]


def _toplam(oduncler: list[Odunc], bugun: date) -> Decimal:
    """Kayitların toplam cezası."""
    return sum((o.ceza(bugun) for o in oduncler), Decimal("0.00"))


def gecikenler_metni(veri: Veri, bugun: date) -> str:
    """Geciken kayıtların metin dökümü."""
    geciken = _geciken(veri, bugun)
    satirlar = [f"Geciken kayıtlar ({bugun}):"]
    for o in geciken:
        satirlar.append(f"  {o.odunc_id} | üye {o.uye_id} | kitap {o.kitap_id} | "
                        f"{o.gecikme(bugun)} gün | {o.ceza(bugun)} TL")
    satirlar.append(f"Toplam ceza: {_toplam(geciken, bugun)} TL")
    return "\n".join(satirlar)


def ceza_metni(veri: Veri, uye_id: str, bugun: date) -> str:
    """Bir üyenin ceza bilgisi- üye yoksa ValueError verir."""
    uye = next((u for u in veri.uyeler if u.uye_id == uye_id), None)
    if uye is None:
        raise ValueError(f"Üye bulunamadı: {uye_id}")
    kayitlar = [o for o in veri.oduncler if o.uye_id == uye_id]
    return f"{uye.ad} ({uye.uye_id}) toplam ceza: {_toplam(kayitlar, bugun)} TL"


def json_yaz(veri: Veri, bugun: date, yol: Path) -> None:
    """Raporu JSON dosyasına yazar para metin olarak tutulacak."""
    geciken = _geciken(veri, bugun)
    rapor = {
        "tarih": bugun.isoformat(),
        "atlanan_satir": veri.atlanan,
        "toplam_ceza": str(_toplam(geciken, bugun)),
        "gecikenler": [
            {"odunc_id": o.odunc_id, "uye_id": o.uye_id, "kitap_id": o.kitap_id,
             "gecikme_gunu": o.gecikme(bugun), "ceza": str(o.ceza(bugun))}
            for o in geciken
        ],
    }
    yol.write_text(json.dumps(rapor, ensure_ascii=False, indent=2), encoding="utf-8")
