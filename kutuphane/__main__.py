
import argparse
import sys
from collections.abc import Sequence
from datetime import date
from pathlib import Path

from . import menu, rapor
from .veri import VeriHatasi, yukle

VARSAYILAN_KLASOR = Path(__file__).resolve().parent.parent / "data"


def main(argv: Sequence[str] | None = None) -> int:
    """Programı çalıştırır; başarıda 0, hatada 1 döndürür."""
    parser = argparse.ArgumentParser(prog="kutuphane", description="Kütüphane yönetim aracı")
    parser.add_argument("--gecikenler", action="store_true", help="geciken kitapları listele")
    parser.add_argument("--ceza", metavar="UYE_ID", help="üyenin cezasını göster")
    parser.add_argument("--json", metavar="DOSYA", help="raporu JSON'a yaz")
    parser.add_argument("--bugun", type=date.fromisoformat, help="referans tarih (YYYY-AA-GG)")
    parser.add_argument("--klasor", type=Path, default=VARSAYILAN_KLASOR, help="CSV klasörü")
    args = parser.parse_args(argv)
    bugun = args.bugun or date.today()

    try:
        veri = yukle(args.klasor)
        print(f"Atlanan bozuk satır: {veri.atlanan}")
        if not (args.gecikenler or args.ceza or args.json):
            menu.calistir(veri, bugun)
            return 0
        if args.gecikenler:
            print(rapor.gecikenler_metni(veri, bugun))
        if args.ceza:
            print(rapor.ceza_metni(veri, args.ceza, bugun))
        if args.json:
            rapor.json_yaz(veri, bugun, Path(args.json))
            print(f"Yazıldı: {args.json}")
    except (VeriHatasi, ValueError, OSError) as hata:
        print(f"Hata: {hata}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
