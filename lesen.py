#!/usr/bin/env python3
"""Liest katalog.txt / reads katalog.txt.
python3 lesen.py               Zahlen anzeigen / show counts
python3 lesen.py jever         Biere suchen / search beers
python3 lesen.py --csv > x.csv alles als CSV / export everything as CSV"""
import csv, sys

SORTEN = dict(A="Ale", I="Pale Ale", S="Stout", W="Weizen", O="Bock", P="Pils", K="Kölsch", T="Alt", M="Märzen", Z="Keller",
              D="Dunkel", H="Hell", E="Export", L="Lager", R="Radler", F="Alkoholfrei", B="Bier")
FELDER = ["marke", "land", "name", "sorte", "alkohol", "ml", "scans", "barcodes", "stammwuerze", "ibu"]

def biere(datei="katalog.txt"):
    with open(datei, encoding="utf-8") as f:
        zeilen = f.read().rstrip("\n").split("\n")
    anzahl = int(zeilen[0].split("\t")[3])
    i = 1 + anzahl
    for zeile in zeilen[1:1 + anzahl]:
        marke, zahl, land = (zeile.split("\t") + ["", ""])[:3]
        for _ in range(int(zahl)):
            f = (zeilen[i].split("\t") + [""] * 8)[:8]
            i += 1
            yield dict(zip(FELDER, [marke, land, f[0], SORTEN.get(f[1], "Bier"), *f[2:]]))
    assert i == len(zeilen), "Datei und Kopfzeile passen nicht zusammen"

if __name__ == "__main__":
    if sys.argv[1:] == ["--csv"]:
        w = csv.DictWriter(sys.stdout, FELDER); w.writeheader(); w.writerows(biere())
    elif len(sys.argv) > 1:
        wort = " ".join(sys.argv[1:]).lower()
        for b in biere():
            if wort in f"{b['marke']} {b['name']}".lower():
                print(b["marke"], "|", b["name"], "|", b["sorte"], "|", b["alkohol"] + " %" if b["alkohol"] else "?", "|", b["land"])
    else:
        alle = list(biere()); print(len(alle), "Biere,", len({b["marke"] for b in alle if b["marke"]}), "Marken")
