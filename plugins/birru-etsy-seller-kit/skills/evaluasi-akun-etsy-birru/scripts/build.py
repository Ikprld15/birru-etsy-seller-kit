#!/usr/bin/env python3
"""Merakit halaman Evaluasi akun Etsy Birru dari template dan skill judul, tag, alt text, serta CS di plugin ini.

Pakai:
  python3 build.py --kurs 18400 --tanggal "12 Desember 2026" --out ./evaluasi-akun-etsy
"""
import argparse, json, re, shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL_DIR = HERE.parent
SKILLS_ROOT = SKILL_DIR.parent
SUMBER = {"judul": "judul-etsy-birru", "tag": "tag-etsy-birru",
          "alt": "alt-text-etsy-birru", "cs": "cs-etsy-birru"}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kurs", type=int, required=True, help="Kurs 1 USD dalam Rupiah, angka bulat")
    ap.add_argument("--tanggal", required=True, help="Tanggal kurs, misalnya '12 Desember 2026'")
    ap.add_argument("--out", required=True, help="Folder hasil")
    a = ap.parse_args()
    if not 1000 <= a.kurs <= 100000:
        sys.exit("Kurs tidak masuk akal. Isi kurs 1 USD dalam Rupiah, misalnya 18400.")
    skills = {}
    for key, name in SUMBER.items():
        f = SKILLS_ROOT / name / "SKILL.md"
        if not f.exists():
            sys.exit(f"Skill {name} tidak ditemukan di {f}")
        txt = f.read_text(encoding="utf-8")
        skills[key] = re.sub(r"^---\n.*?\n---\n", "", txt, count=1, flags=re.S).strip()
    blob = json.dumps(skills, ensure_ascii=False).replace("<", "\\u003c")
    tanggal = re.sub(r"[^0-9A-Za-z ]", "", a.tanggal).strip()
    html = (SKILL_DIR / "assets" / "template.html").read_text(encoding="utf-8")
    html = html.replace("__KURS__", str(a.kurs)).replace("__KURS_TANGGAL__", "per " + tanggal)
    html = html.replace("__SKILLS_JSON__", blob)
    out = Path(a.out)
    (out / "contoh").mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(html, encoding="utf-8")
    for img in sorted((SKILL_DIR / "assets" / "contoh").glob("*.jpg")):
        shutil.copy(img, out / "contoh" / img.name)
    files = ["index.html"] + ["contoh/" + p.name for p in sorted((out / "contoh").glob("*.jpg"))]
    print(json.dumps({"folder": str(out.resolve()), "files": files}, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
