"""İki teslimi aynı zamanlarda tam çözünürlüklü PNG olarak incelemeye hazırlar."""
import argparse
import json
import math
import subprocess
from pathlib import Path


def probe(path):
    data = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_streams", "-show_format",
        "-of", "json", str(path),
    ])
    info = json.loads(data)
    stream = next((s for s in info["streams"] if s["codec_type"] == "video"
                   and not s.get("disposition", {}).get("attached_pic")), None)
    if stream is None:
        raise ValueError(f"Video akışı bulunamadı: {path}")
    duration = float(stream.get("duration") or info["format"]["duration"])
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError(f"Video süresi okunamadı: {path}")
    return stream, duration


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("--onceki", type=Path)
    parser.add_argument("--saniye", nargs="+", type=float, required=True)
    parser.add_argument("--cikti", type=Path, required=True, help="Yeni kontrol klasörü")
    args = parser.parse_args()
    jobs = []
    for label, path in [("guncel", args.video), ("onceki", args.onceki)]:
        if path is None:
            continue
        stream, duration = probe(path)
        for pos, t in enumerate(args.saniye, 1):
            if not 0 <= t < duration:
                parser.error(f"{path.name}: {t} saniye, video aralığı dışında (süre {duration:g})")
            out = args.cikti / f"{pos:02}-{t:g}s-{label}.png"
            jobs.append((path, stream["index"], t, out))
    args.cikti.mkdir(parents=True, exist_ok=False)
    for path, index, t, out in jobs:
        subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-n", "-ss", str(t),
                        "-i", str(path), "-map", f"0:{index}", "-frames:v", "1", str(out)],
                       check=True)
        if not out.exists() or not out.stat().st_size:
            raise ValueError(f"{path.name}: {t:g} saniyede kare alınamadı")
        print(out)


if __name__ == "__main__":
    main()
