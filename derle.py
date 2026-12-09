#!/usr/bin/env python3
"""kora-slicer'ı derler.

Kora derleyicisinin yolu sırayla şuralardan bulunur:
  1) KORA_YOLU ortam değişkeni
  2) ../kora (bu reponun yanındaki klon)

Kullanım:  python derle.py [-o cikti]
"""
import argparse
import os
import subprocess
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent


def kora_yolu() -> Path:
    aday = os.environ.get("KORA_YOLU")
    yol = Path(aday).resolve() if aday else (KOK.parent / "kora").resolve()
    if not (yol / "bootstrap" / "cli.py").exists():
        sys.exit(
            f"Kora derleyicisi bulunamadı: {yol}\n"
            "https://github.com/evertyege/kora reposunu bu klasörün yanına klonla "
            "veya KORA_YOLU ortam değişkenini ayarla."
        )
    return yol


def derle(cikti: Path) -> Path:
    kora = kora_yolu()
    giris = KOK / "src" / "ana.kora"
    komut = [sys.executable, "-m", "bootstrap.cli", "derle", str(giris), "-o", str(cikti.resolve())]
    sonuc = subprocess.run(komut, cwd=kora, capture_output=True, text=True, encoding="utf-8")
    if sonuc.returncode != 0:
        sys.exit(f"Derleme başarısız:\n{sonuc.stdout}{sonuc.stderr}")
    return cikti


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="kora-slicer'ı derle")
    ap.add_argument("-o", "--cikti", type=Path, default=KOK / ("kora-slicer.exe" if os.name == "nt" else "kora-slicer"))
    args = ap.parse_args()
    print("Derlendi:", derle(args.cikti))
