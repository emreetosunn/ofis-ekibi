"""Seçilen projenin marka dosyasını bul veya onaylı marka notundan oluştur."""
import argparse
import os
from pathlib import Path
import tempfile


def proje_dosyasi(root, path):
    path = (root / path).resolve()
    if not path.is_relative_to(root) or not path.is_file():
        raise ValueError(f"Seçili proje içinde dosya bulunamadı: {path}")
    return path


def marka_belgesi(root, kaynak):
    root = root.resolve(strict=True)
    hedef = root / ".agents/product-marketing.md"
    if not hedef.resolve().is_relative_to(root):
        raise ValueError("Marka dosyası seçili proje klasörünün dışında.")
    if hedef.exists():
        return proje_dosyasi(root, hedef)
    for eski in (".claude/product-marketing.md", ".agents/product-marketing-context.md",
                 ".claude/product-marketing-context.md"):
        if (root / eski).is_file():
            return proje_dosyasi(root, eski)
    if not kaynak:
        raise ValueError("Marka belgesi yok. Onaylı marka notu varsa --kaynak ile ver.")
    belge = proje_dosyasi(root, kaynak)
    icerik = belge.read_text(encoding="utf-8").strip()
    if not icerik or belge.suffix.lower() not in (".md", ".txt"):
        raise ValueError("Marka notu dolu bir Markdown veya metin dosyası olmalı.")
    hedef.parent.mkdir(exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=hedef.parent, mode="w", encoding="utf-8") as tmp:
        tmp.write(f"# Marka bilgisi\n\nKaynak · `{belge.relative_to(root)}`\n\n{icerik}\n")
        tmp.flush()
        try:
            os.link(tmp.name, hedef)
        except FileExistsError:
            pass
    return proje_dosyasi(root, hedef)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("proje", type=Path)
    parser.add_argument("--kaynak", type=Path, help="Yalnızca kalıcı ve onaylı marka bilgisi içeren not")
    args = parser.parse_args()
    try:
        print(marka_belgesi(args.proje, args.kaynak))
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")
