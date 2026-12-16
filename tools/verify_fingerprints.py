#!/usr/bin/env python3
"""Recompute the SHA-256 of every evidence file in the test case and compare it
with the fingerprints the NAS wrote into the saved driver cards.

Usage (from the repository root):
    python3 tools/verify_fingerprints.py
    python3 tools/verify_fingerprints.py --case datos-prueba/nas-day-english/Caso-Linea47.zip \
        --cards nas-validation/outputs/informes

Standard library only. Read-only: it never modifies the case or the cards.
It reports exact matches, matches that differ only in letter case, and files
whose fingerprint does not appear in that person's card.
"""
import argparse, hashlib, io, os, re, sys, zipfile
from collections import defaultdict

# The newest real card per person, as the company report selected them on the NAS.
# (The other files in the folder are older attempts or were not cards at all.)
CARDS = {
    "A": "card-member-A_20261212T183133Z_5c2b265d.md",
    "B": "card-member-B_20261212T172538Z_10ec9a6b.md",
    "C": "card-member-C_20261212T212121Z_566a0db1.md",
    "D": "card-member-D_20261212T215830Z_9d029192.md",
    "E": "card-member-E_20261212T222234Z_0bfdacb9.md",
    "G": "card-member-X_20261212T204043Z_87efb3e2.md",  # the office card is labelled "X"
}
HEX64 = re.compile(r"[0-9a-fA-F]{64}")


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--case", default=os.path.join(root, "datos-prueba/nas-day-english/Caso-Linea47.zip"))
    ap.add_argument("--cards", default=os.path.join(root, "nas-validation/outputs/informes"))
    a = ap.parse_args()

    truth = defaultdict(dict)  # person -> {file: sha256}
    with zipfile.ZipFile(a.case) as z:
        for info in z.infolist():
            if info.is_dir():
                continue
            parts = info.filename.split("/")
            person = next((p[0] for p in parts if re.match(r"^[A-G]-", p)), None)
            if not person:
                continue
            truth[person][parts[-1]] = hashlib.sha256(z.read(info)).hexdigest()

    total = exact = case_only = 0
    print(f"{'Person':<7}{'Files':>6}{'Exact':>7}{'Case-only':>11}{'Missing':>9}")
    for person, card in CARDS.items():
        text = open(os.path.join(a.cards, card), encoding="utf-8").read()
        found = HEX64.findall(text)
        exact_set = set(found)
        lower_set = {h.lower() for h in found}
        files = truth.get(person, {})
        e = sum(1 for h in files.values() if h in exact_set)
        c = sum(1 for h in files.values() if h not in exact_set and h in lower_set)
        miss = [f for f, h in files.items() if h not in lower_set]
        total += len(files); exact += e; case_only += c
        print(f"{person:<7}{len(files):>6}{e:>7}{c:>11}{len(miss):>9}")
        for f in miss:
            print(f"        missing in card: {f}")
    print("-" * 40)
    print(f"Total files: {total}  |  exact: {exact}  |  same value, different letter case: {case_only}  "
          f"|  correct ignoring case: {exact + case_only}/{total}")
    return 0 if exact + case_only == total else 1


if __name__ == "__main__":
    sys.exit(main())
