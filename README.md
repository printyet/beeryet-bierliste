# BeerYet Bierliste

Die Bierliste der iPhone-App [BeerYet](https://apps.apple.com/app/id6850707923): **180.981 Biere von über 16.600 Marken aus aller Welt** und 2.406 Brauereien aus Deutschland, Österreich und der Schweiz. Stand: BeerYet 1.0 bis 1.0.2.

*English: this is the beer list used by the iPhone app BeerYet, published under the Open Database License. See [below](#english).*

| Datei | Inhalt |
|---|---|
| `katalog.txt` | alle Marken und Biere |
| `brauereien.json` | Brauereien mit Ort und Lage |
| `lesen.py` | liest die Liste, sucht darin oder macht eine CSV-Datei daraus |

```sh
python3 lesen.py jever
python3 lesen.py --csv > biere.csv
```

## Aufbau

**`katalog.txt`** ist UTF-8, die Felder sind mit Tabulator getrennt, leere Felder am Zeilenende fehlen.

1. Kopfzeile: Fassung, Datum, Kennung, Zahl der Marken, Zahl der Biere, Quellen
2. Je Marke eine Zeile: Name, Zahl ihrer Biere, Land, `c` = Craft-Brauerei, vier Farben (je sechs Hex-Stellen), Ort, Gründungsjahr, Webadresse. Die erste Marke ohne Namen sammelt Biere, deren Marke unbekannt ist
3. Je Bier eine Zeile, in der Reihenfolge der Marken: Name, Sorte, Alkohol in %, Menge in ml, Scans bei Open Food Facts, Barcodes, Stammwürze in °P, Bittere in IBU

Sorten: `A` Ale, `I` Pale Ale, `S` Stout, `W` Weizen, `O` Bock, `P` Pils, `K` Kölsch, `T` Alt, `M` Märzen, `Z` Keller, `D` Dunkel, `H` Hell, `E` Export, `L` Lager, `R` Radler, `F` Alkoholfrei, `B` nicht bekannt

**`brauereien.json`**: `n` Name, `o` Ort, `l` Land, `la`/`lo` Breite und Länge, `m` Marke in der Bierliste, `x` weitere Namen

## Quellen

| Quelle | Lizenz |
|---|---|
| [Open Food Facts](https://world.openfoodfacts.org) | ODbL 1.0 |
| [OpenStreetMap](https://www.openstreetmap.org/copyright), © OpenStreetMap-Mitwirkende | ODbL 1.0 |
| Open Beer Database (openbeerdb.com) | ODbL 1.0 |
| [Wikipedia](https://www.wikipedia.org), mehrere Sprachen | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| [Wikidata](https://www.wikidata.org) | CC0 |
| [openbeer](https://github.com/openbeer) | gemeinfrei |
| [Open Brewery DB](https://www.openbrewerydb.org), © 2025 Open Brewery DB | MIT |
| British Columbia und Ontario | Contains information licensed under the Open Government Licence – British Columbia and the Open Government Licence – Ontario |
| data.ct.gov, data.montgomerycountymd.gov | gemeinfrei |
| Angaben der Brauereien (Name, Alkohol, Stammwürze, Bittere, Farben), gefunden mit [Common Crawl](https://commoncrawl.org) | nur einzelne Angaben, keine Texte oder Bilder |

Die Daten wurden zusammengeführt, bereinigt und von Hand ergänzt.

## Lizenz

Die Datenbank steht unter der **Open Database License (ODbL) 1.0**, siehe [LICENSE](LICENSE). Du darfst sie nutzen, verändern und weitergeben, wenn du die Quellen nennst und deine veränderte Fassung unter denselben Bedingungen weitergibst. Angaben aus Wikipedia stehen unter CC BY-SA 4.0.

Marken gehören ihren Inhabern. Logos und Fotos sind nicht enthalten. Alle Angaben ohne Gewähr.

Fehler gefunden oder fehlt ein Bier? Schreib gern ein [Issue](../../issues).

## English

This is the beer list used by the iPhone app BeerYet: 180,981 beers from more than 16,600 brands, plus 2,406 breweries in Germany, Austria and Switzerland. It combines the sources listed above, cleaned up and extended by hand.

`katalog.txt` is tab-separated UTF-8: a header line, one line per brand (name, number of beers, country, craft flag, colors, city, year founded, website), then one line per beer in brand order (name, style, ABV, volume in ml, scans, barcodes, original gravity in °P, IBU). Run `python3 lesen.py --csv > beers.csv` to get a CSV file.

The database is made available under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Facts taken from Wikipedia are available under CC BY-SA 4.0. Brand names belong to their owners. No warranty.
