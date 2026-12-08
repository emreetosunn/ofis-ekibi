"""Ofis Ekibi için taşınabilir macOS kurulumu."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

PACKAGE = Path(__file__).resolve().parents[1]
RES = PACKAGE / "resources"
REPOS = json.loads((RES / "repos.json").read_text())
DEFAULT_RUNTIME = Path.home() / ".local/share/ofis-ekibi/v1"


def run(*args, cwd=None, capture=False):
    return subprocess.run(args, cwd=cwd, check=True, stdout=subprocess.PIPE if capture else None).stdout


def fetch(item, runtime):
    name, (upstream, revision) = item
    target = runtime / name
    if target.exists():
        if run("git", "rev-parse", "HEAD", cwd=target, capture=True).decode().strip() != revision:
            raise RuntimeError(f"Kaynak sürümü beklenenden farklı: {target}")
        return
    print(f"Kaynak indiriliyor: {name}", flush=True)
    with tempfile.TemporaryDirectory(dir=runtime) as tmp:
        checkout = Path(tmp) / "repo"
        run("git", "init", "-q", checkout)
        run("git", "remote", "add", "origin", f"https://github.com/{upstream}.git", cwd=checkout)
        skill_dirs = {
            "hyperframes": ["skills/hyperframes", "skills/hyperframes-cli"],
            "marketingskills": ["skills/product-marketing", "skills/ad-creative"],
        }
        if name in skill_dirs:
            run("git", "sparse-checkout", "init", "--cone", cwd=checkout)
            run("git", "sparse-checkout", "set", *skill_dirs[name], cwd=checkout)
        for attempt in range(3):
            try:
                run("git", "fetch", "-q", "--depth=1", "--filter=blob:none", "origin", revision, cwd=checkout)
                run("git", "-c", "advice.detachedHead=false", "checkout", "-q", "--detach", revision, cwd=checkout)
                break
            except subprocess.CalledProcessError:
                if attempt == 2:
                    raise
                time.sleep(2)
        checkout.rename(target)


def npm_install(folder):
    print(f"Node bağımlılıkları: {folder.name}", flush=True)
    run("npm", "ci", "--no-audit", "--no-fund", cwd=folder)


def prepare(runtime):
    cli = runtime / "runtime"
    cli.mkdir(exist_ok=True)
    for name in ["package.json", "package-lock.json"]:
        shutil.copyfile(RES / name, cli / name)
    shot = runtime / "video-shotcraft/template"
    montage = runtime / "OpenMontage"
    lemo = runtime / "lemo-opuscar"
    kit = runtime / "claude-animation-skills/kit"
    for folder in [shot, cli, montage / "remotion-composer", lemo, kit]:
        npm_install(folder)
    for folder, env, spec in [
        (runtime / "video-use", runtime / "video-use-env", ["."]),
        (montage, montage / ".venv", ["-r", "requirements.txt"]),
        (lemo, lemo / ".venv", ["-r", "requirements.txt"]),
    ]:
        print(f"Python bağımlılıkları: {folder.name}", flush=True)
        run(sys.executable, "-m", "venv", env)
        run(env / "bin/python", "-m", "pip", "install", "--disable-pip-version-check", "-q", *spec, cwd=folder)
        run(env / "bin/python", "-m", "pip", "check", cwd=folder)
    run("node", "node_modules/playwright-core/cli.js", "install", "chromium-headless-shell", cwd=lemo)
    run("node", "node_modules/playwright/cli.js", "install", "chromium", cwd=kit)
    gsap = kit / "vendor/gsap.min.js"
    gsap.parent.mkdir(exist_ok=True)
    checksum = "28033e449a31ebcc396e5be8b13b63152bf03094288fb5867034321927bce087"
    if not gsap.is_file() or hashlib.sha256(gsap.read_bytes()).hexdigest() != checksum:
        with tempfile.NamedTemporaryFile(dir=gsap.parent) as payload:
            run("curl", "-fsSL", "--retry", "3", "https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js", "-o", payload.name)
            if hashlib.sha256(Path(payload.name).read_bytes()).hexdigest() != checksum:
                raise RuntimeError("GSAP dosyasının sağlaması uyuşmuyor.")
            shutil.copyfile(payload.name, gsap)
    run(cli / "node_modules/.bin/hyperframes", "--version", cwd=cli)
    run("npx", "--yes", "hyperframes@0.8.34", "--version", cwd=kit)


def render_test(runtime):
    modules = runtime / "video-shotcraft/template/node_modules"
    with tempfile.TemporaryDirectory(dir=runtime) as tmp:
        scene = Path(tmp)
        (scene / "node_modules").symlink_to(modules, target_is_directory=True)
        shutil.copyfile(RES / "kontrol.tsx", scene / "kontrol.tsx")
        mp4 = scene / "test.mp4"
        browser = run("node", "-p", "require('playwright').chromium.executablePath()", cwd=runtime / "claude-animation-skills/kit", capture=True).decode().strip()
        run(modules / ".bin/remotion", "render", "kontrol.tsx", "OfisKontrol", mp4, "--codec=h264", "--concurrency=1", f"--browser-executable={browser}", cwd=scene)
        info = json.loads(run("ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries", "stream=codec_name,width,height,nb_read_frames,avg_frame_rate,duration", "-of", "json", mp4, capture=True))["streams"][0]
        if (info["codec_name"], info["width"], info["height"], info["nb_read_frames"], info["avg_frame_rate"]) != ("h264", 320, 240, "24", "24/1"):
            raise RuntimeError(f"Test videosunun biçimi beklenenden farklı: {info}")
        frames = run("ffmpeg", "-v", "error", "-i", mp4, "-vf", "select='eq(n,0)+eq(n,23)'", "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-", capture=True)
        size = 320 * 240 * 3
        def gold(frame, x):
            offset = frame * size + (166 * 320 + x) * 3
            r, g, b = frames[offset:offset+3]
            return r > 200 and g > 130 and b < 150
        if len(frames) != size * 2 or [gold(i, x) for i in (0, 1) for x in (48, 208)] != [True, False, False, True]:
            raise RuntimeError("React animasyonunun ilk ve son karedeki hareketi doğrulanamadı.")
        mp4.replace(runtime / "kurulum-testi.mp4")
    return info


def install_skills(runtime, skills):
    office = runtime / "ofis-ekibi"
    if PACKAGE != office:
        shutil.copytree(PACKAGE, office, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"))
    targets = {"video-use": runtime / "video-use", "video-shotcraft": runtime / "video-shotcraft"}
    for name in ("hyperframes", "hyperframes-cli"):
        targets[name] = runtime / "hyperframes/skills" / name
    for name in ("product-marketing", "ad-creative"):
        targets[name] = runtime / "marketingskills/skills" / name
    for adapter in sorted((RES / "adapters").glob("*.md")):
        dest = runtime / "adapters" / adapter.stem
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "SKILL.md").write_text(adapter.read_text().replace("~/.local/share/ofis-ekibi/v1", str(runtime)))
        targets[adapter.stem] = dest
    targets["ofis-ekibi"] = office
    for target in targets.values():
        if not (target / "SKILL.md").is_file():
            raise RuntimeError(f"Skill eksik: {target}")
    skills.mkdir(parents=True, exist_ok=True)
    backup = runtime / "yedekler" / time.strftime("%Y%m%d-%H%M%S")
    changed = []
    try:
        for name, target in targets.items():
            link = skills / name
            if link.resolve() == target:
                continue
            old = None
            if os.path.lexists(link):
                backup.mkdir(parents=True, exist_ok=True)
                old = backup / name
                link.rename(old)
            changed.append((link, old))
            link.symlink_to(target, target_is_directory=True)
    except Exception:
        for link, old in reversed(changed):
            if link.is_symlink():
                link.unlink()
            if old:
                old.rename(link)
        raise
    return list(targets)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--skills-dir", type=Path, default=Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")) / "skills")
    args = parser.parse_args()
    runtime = DEFAULT_RUNTIME
    runtime.mkdir(parents=True, exist_ok=True)
    skills = args.skills_dir.expanduser().resolve()
    os.environ["GIT_TERMINAL_PROMPT"] = "0"
    with (runtime / ".kurulum.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        with ThreadPoolExecutor(max_workers=3) as workers:
            list(workers.map(lambda pair: fetch(pair, runtime), REPOS.items()))
        prepare(runtime)
        print("React ve Remotion ile hareketli MP4 kontrol ediliyor.", flush=True)
        info = render_test(runtime)
        names = install_skills(runtime, skills)
        receipt = {"version": "0.3.0", "skills_dir": str(skills), "skills": names, "repos": REPOS, "render": str(runtime / "kurulum-testi.mp4"), "video": info}
        draft = runtime / ".kurulum.json.tmp"
        draft.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
        draft.replace(runtime / "kurulum.json")
    print(f"Kurulum tamamlandı. Codex’i yeniden aç. Test videosu: {runtime / 'kurulum-testi.mp4'}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as error:
        sys.exit(f"Kurulum tamamlanamadı: {error}")
