# EinfachGehalten Schubladen-Baukasten

Eigenes Design von EinfachGehalten: offene Boxen mit abgerundeten Ecken, die zusammen eine Schublade genau ausfüllen. Der Generator erzeugt aus den Innenmaßen der Schublade fertige STL-Dateien für Bambu Studio.

## Fertige Dateien für deine Schublade (40 × 50 × 7 cm)

Ordner `ausgabe/40x50x7/`:

![Vorschau](ausgabe/40x50x7/schublade-40x50x7_vorschau.png)

| Box | Größe (mm) | Filament (ca.) | Idee für den Inhalt |
|---|---|---|---|
| R1-1 (vorne links) | 198,5 × 248,5 × 60 | 181 g | Kochlöffel-Kleinkram, Schere, Öffner |
| R1-2, R1-3 (vorne rechts) | je 99 × 248,5 × 60 | je 119 g | Schäler, Messbecher, Klammern |
| R2-1 bis R2-4 (hinten) | je 99 × 248,5 × 60 | je 119 g | Messer, Gabeln, Löffel, Teelöffel |
| **Zusammen** | 7 Boxen | **ca. 895 g PETG** | |

**Annahmen:** Breite 40 cm (links-rechts), Tiefe 50 cm (vorne-hinten), Höhe 7 cm. Wenn es bei deiner Schublade andersherum ist (50 cm breit, 40 cm tief), sag Bescheid, dann rechne ich neu. Die Boxen sind 1 cm niedriger als die Schublade, damit nichts an der Arbeitsplatte hängen bleibt. Zur Schubladenwand bleibt rundherum 1 mm Luft, zwischen den Boxen 0,5 mm.

## So druckst du sie (Bambu Lab P2S)

1. **Zuerst nur eine Box testen:** `schublade-40x50x7_R2-1_99x248.5x60.stl` (ca. 119 g). Prüfen, ob sie gut in die Schublade passt und stabil genug ist. Erst dann den Rest drucken.
2. In Bambu Studio: Datei → Importieren → STL. Die Box liegt schon richtig herum (offene Seite oben).
3. Einstellungen:
   - Filament: **PETG**
   - Schichthöhe: 0,2 mm
   - **Wandlinien: 4** (die Wand ist 1,6 mm dick, bei 0,4-mm-Düse sind das genau 4 Linien, dann ist sie komplett massiv)
   - Druckplatte: strukturierte PEI-Platte (Textured PEI). Auf glatter PEI-Platte haftet PETG oft zu stark, dann Klebestift als Trennschicht.
   - Stützen: keine nötig
4. Zwei schmale Boxen passen zusammen auf eine Platte. Verteilung (aus `schublade-40x50x7_info.json`):
   - Platte 1: R1-1
   - Platte 2: R1-2 + R1-3
   - Platte 3: R2-1 + R2-2
   - Platte 4: R2-3 + R2-4
5. **Nach dem Druck notieren:** Druckzeit und Filamentverbrauch laut Bambu Studio, und ob die Box gut passt. Damit rechnen wir echte Preise.

## Wichtig für den Preis

Eine ganze Schublade dieser Größe braucht **ca. 900 g PETG (ca. 18 € Material)** und, je nach Geschwindigkeit, voraussichtlich **viele Stunden Druckzeit** (genaue Zeit zeigt Bambu Studio). Die früher angenommenen 200 g und 29,99 € für einen Schubladen-Einsatz gelten nur für kleine Schubladen oder einzelne Boxen. **Der Preis muss sich nach der Größe der Schublade richten.** Sobald die echten Werte vom Testdruck da sind, rechnen wir Preisstufen aus.

Weniger Material geht so (mit Neuberechnung):
- Wand 1,2 mm statt 1,6 mm (3 Linien): ca. 750 g
- zusätzlich Boxen 5 cm statt 6 cm hoch: ca. 670 g

## Neue Größen erzeugen

```bash
pip install manifold3d trimesh matplotlib
python3 generator.py --breite 400 --tiefe 500 --hoehe 70 --layout "2,1,1/1,1,1,1" --name schublade-40x50x7 --out ausgabe/40x50x7
```

- `--layout` beschreibt die Reihen **von vorne nach hinten**, getrennt durch `/`. In jeder Reihe stehen relative Breiten, getrennt durch Komma. `2,1,1` heißt: eine doppelt breite Box und zwei schmale.
- Ist eine Box länger als 250 mm (Druckbereich des P2S), bricht der Generator ab und sagt, was zu ändern ist (mehr Reihen oder mehr Boxen pro Reihe).
- Weitere Einstellungen: `--wand`, `--boden`, `--hoehe-abzug`, `--spiel`, `--luecke`, `--radius`. Übersicht mit `python3 generator.py --help`.

Für Kundenbestellungen auf Etsy: Maße aus dem Personalisierungsfeld eintragen, Layout passend zur Verwendung wählen, Dateien erzeugen, drucken. Oder schick mir die Maße, dann erzeuge ich die Dateien.

## Herkunft des Designs

Erstellt am 3. Dezember 2026 für EinfachGehalten, mit Hilfe von KI (Claude) als Programm umgesetzt. Kein fremdes Modell als Vorlage. Wenn Etsy beim Einstellen nach dem Einsatz von KI fragt, entsprechend angeben.
