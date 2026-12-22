# EinfachGehalten: Sortiment aus dem eigenen 3D-Drucker

> **Stand 22. Dezember 2026:** Der Shop heißt jetzt EinfachGehalten (vorher Ohnebohr) und verkauft lustige Halter für Handy, Kopfhörer und Controller statt Küchen-Ordnung. Die Küchen-, Bad- und Flurprodukte unten sind zurückgestellt. Herstellerpflichten (Abschnitt 5) und Lizenzen (5a) gelten weiter.

Stand: 3. Dezember 2026 · Ersetzt das Dropshipping-Sortiment aus `docs/startprodukte.md`

**Entscheidungen des Inhabers (3. Dezember 2026):**
- Alle Produkte werden **selbst gedruckt** (Bambu Lab P2S). Kein Dropshipping, das kann später dazukommen.
- **Vier Kategorien:** Küche, Bad, Flur & Garderobe, Schreibtisch & Gaming
- Das Versprechen bleibt: **ohne Bohren.** Neu dazu kommt: **passend gedruckt**, also nach Maß oder für die Stärke deiner Tür, deines Tisches oder deiner Duschwand.

---

## 1. Grundidee: ein System, vier Räume

Statt für jede Kategorie bei null anzufangen, bauen die Produkte aufeinander auf. Aus `marketing-plan` stammt der Grundsatz „ein Asset, viele Erträge“, und hier heißt das: **eine Entwicklung, mehrere Produkte.**

| Bauprinzip | Wie es funktioniert | Kommt vor in |
|---|---|---|
| **Baukasten für Schubladen** | Boxen in festen Rastermaßen, die zusammen jede Schublade füllen. Ein Design, beliebig kombinierbar. | Küche, Bad, Schreibtisch |
| **Klemmen und Einhängen nach Stärke** | Ein Haken oder Halter, angepasst an die Stärke von Tür, Tischplatte oder Glas. Einmal konstruiert, für jede Stärke neu ausgegeben. | Flur, Bad, Schreibtisch, Küche |
| **Stehende Ordnungshelfer** | Teile, die nur hingestellt werden | Flur, Küche |

Das spart dir Entwicklungszeit und passt genau zur größten Sorge der Kunden („Passt das bei mir?“).

---

## 2. Die Produkte

⭐ = Startauswahl. Mit diesen 6 Produkten öffnet der Shop, jede Kategorie hat damit von Anfang an mindestens ein Produkt. Die übrigen kommen nach den ersten Bestellungen dazu.

### Küche (Kernkategorie)

| # | Produkt | Bauprinzip | Material | Hinweise |
|---|---|---|---|---|
| **K1** ⭐ | **Schubladen-Einsatz nach Maß**: Kunde gibt Breite, Tiefe und Höhe der Schublade ein und bekommt passende Boxen | Baukasten | PETG | Der Druckraum des P2S ist kleiner als eine Schublade, deshalb mehrere Boxen, die zusammen passen. Das wichtigste Produkt im Shop. |
| **K2** ⭐ | **Gewürzeinsatz nach Maß**: schräge Stufen, Gläser liegen mit dem Etikett nach oben | Baukasten | PETG | Glasdurchmesser beim Kauf abfragen |
| K3 | **Folien- und Deckelhalter zum Einhängen** an der Schranktür | Klemmen nach Stärke | PETG | Türstärke des Schranks abfragen, meist 16–19 mm |

### Bad

| # | Produkt | Bauprinzip | Material | Hinweise |
|---|---|---|---|---|
| **B1** ⭐ | **Haken für die Duschwand aus Glas**, 2er-Set, für Handtuch und Bademantel | Klemmen nach Stärke | **PETG oder ASA** (Nässe, Wärme) | Glasstärke beim Kauf wählen, meist 6 oder 8 mm. Kratzschutz an der Innenseite einplanen. |
| B2 | **Organizer für Bad-Schubladen nach Maß** | Baukasten | PETG | Gleiches System wie K1, kaum Zusatzaufwand |

### Flur & Garderobe

| # | Produkt | Bauprinzip | Material | Hinweise |
|---|---|---|---|---|
| **F1** ⭐ | **Türhaken zum Einhängen**, 2er-Set, für Jacken, Taschen, Handtücher | Klemmen nach Stärke | PETG | Zimmertüren sind meist um 40 mm stark, Stärke trotzdem abfragen. **Belastung selbst testen und dokumentieren**, bevor du eine Zahl angibst. |
| F2 | **Schuh-Stapelhilfe**, 4er-Set: zwei Schuhe übereinander auf dem Platz von einem | Stehend | PETG | Leicht zu zeigen: halbe Fläche im Schuhregal |
| F3 | **Ablage für Schlüssel und Brille** | Stehend | PETG oder PLA | Einfacher Einstieg, gutes Geschenk |

### Schreibtisch & Gaming

| # | Produkt | Bauprinzip | Material | Hinweise |
|---|---|---|---|---|
| **S1** ⭐ | **Headset-Halter zum Klemmen** an die Tischkante | Klemmen nach Stärke | PETG | Tischstärke abfragen. Passt gut zu Leuten, die sich für 3D-Druck interessieren. |
| S2 | **Kabelclips zum Klemmen** an die Tischkante, Set | Klemmen nach Stärke | PETG | Klein, leicht, günstig im Versand |
| S3 | **Organizer für Schreibtisch-Schubladen nach Maß** | Baukasten | PETG | Gleiches System wie K1 |

**Gewählte Reihenfolge:** Das Baukasten-System (K1) entwickelst du zuerst, daraus entstehen später B2 und S3 fast ohne Mehraufwand. Danach kommt ein Klemmteil (F1), denn sobald eines funktioniert, sind B1, S1, S2 und K3 Varianten davon.

---

## 3. Margen-Rechnung (Beispielwerte)

**Rechenweg pro Bestellung:**

```
Rohgewinn = Verkaufspreis
          − Material (Filament, Annahme 20 €/kg PETG, 25 €/kg ASA)
          − Strom (Annahme ca. 0,10–0,20 € pro Druck)
          − Ausschuss und Fehldrucke (Annahme 15 % vom Material)
          − Verpackung
          − Versand
          − Zahlungsgebühren (Annahme 3 % + 0,30 €)
          − Rücklage für Rücksendungen (2 % bei Maßanfertigung, sonst 5 %)
```

Annahme Umsatzsteuer: Kleinunternehmer (§ 19 UStG). Die Versandkosten sind Schätzungen. Kleine, flache Teile als Brief oder Warenpost, Schubladen-Einsätze als Päckchen. Aktuelle Preise bei der Post bzw. DHL prüfen.

| Produkt | Verkaufspreis | Filament | Material | Strom | Ausschuss | Verpackung | Versand | Gebühren | Rücklage | **Rohgewinn** | **Marge** |
|---|---|---|---|---|---|---|---|---|---|---|---|
| K1 Schubladen-Einsatz nach Maß | 29,99 € | ca. 200 g | 4,00 € | 0,20 € | 0,60 € | 1,00 € | 4,50 € | 1,20 € | 0,60 € | **17,89 €** | **60 %** |
| K2 Gewürzeinsatz nach Maß | 24,99 € | ca. 180 g | 3,60 € | 0,20 € | 0,54 € | 1,00 € | 4,50 € | 1,05 € | 0,50 € | **13,60 €** | **54 %** |
| B1 Duschwand-Haken 2er (ASA) | 12,99 € | ca. 30 g | 0,75 € | 0,10 € | 0,11 € | 0,60 € | 3,00 € | 0,69 € | 0,65 € | **7,09 €** | **55 %** |
| F1 Türhaken 2er | 12,99 € | ca. 50 g | 1,00 € | 0,10 € | 0,15 € | 0,60 € | 3,00 € | 0,69 € | 0,65 € | **6,80 €** | **52 %** |
| S1 Headset-Halter | 14,99 € | ca. 70 g | 1,40 € | 0,10 € | 0,21 € | 0,60 € | 3,00 € | 0,75 € | 0,75 € | **8,18 €** | **55 %** |
| K3 Folienhalter | 12,99 € | ca. 60 g | 1,20 € | 0,10 € | 0,18 € | 0,60 € | 3,00 € | 0,69 € | 0,65 € | **6,57 €** | **51 %** |

**Was die Rechnung zeigt:**
- Die Margen liegen deutlich über denen beim Dropshipping (31–40 %). Der größte Kostenblock ist **der Versand**, nicht das Material.
- **Deine Zeit fehlt in der Rechnung.** Maße übernehmen, Druck starten, nacharbeiten und verpacken dauert pro Bestellung etwa 10–20 Minuten. Bei K1 bleiben dann umgerechnet trotzdem gut 50 € pro Arbeitsstunde, bei kleinen Teilen deutlich weniger.
- **Kleine Teile lohnen sich vor allem im Paket mit anderen.** Ein Mindestbestellwert für kostenlosen Versand oder Sets (z. B. Türhaken plus Schuh-Stapelhilfe) erhöhen den Warenkorb.
- Die Gramm-Angaben sind Schätzungen. **Nach dem ersten Druck die echten Werte aus Bambu Studio eintragen**, die Software zeigt Filamentverbrauch und Druckzeit an.

---

## 4. Kapazität

- Der P2S druckt allein, auch über Nacht. Begrenzt wird die Menge durch **deine Zeit** für Nacharbeit, Verpacken und Versand.
- Bei 5–10 Stunden pro Woche (davon ein Teil für Videos) sind am Anfang etwa **10–15 Bestellungen pro Woche** realistisch.
- Bewährte Teile auf Vorrat drucken (z. B. Türhaken in 40 mm, Duschhaken in 6 und 8 mm). Maßanfertigungen druckst du nach Bestellung.
- Lieferzeit auf der Produktseite ehrlich angeben, z. B. „Wird nach Bestellung für dich gedruckt, Versand in 2–4 Werktagen“.

---

## 5. Pflichten als Hersteller

> Keine Rechtsberatung. Vor dem Start mit dem Anbieter deiner Rechtstexte oder einer IHK-Beratung abklären.

Mit dem eigenen Drucker bist du **Hersteller**, nicht mehr nur Händler. Daraus folgen mehr Pflichten:

- **Produktsicherheit (GPSR):** Name und Anschrift auf dem Produkt oder, wenn das nicht geht, auf der Verpackung. Dazu eine Artikel- oder Chargennummer, Sicherheitshinweise auf Deutsch, eine kurze schriftliche Risikobewertung je Produkt und technische Unterlagen, die du 10 Jahre aufbewahrst.
- **Produkthaftung:** Wenn ein Haken bricht und etwas kaputt geht, haftest du. **Eine Betriebshaftpflicht mit Produkthaftpflicht** abschließen, bevor du verkaufst.
- **Angaben zur Belastbarkeit** (z. B. „trägt 3 kg“) nur nach eigenem, dokumentiertem Test, mit Sicherheitspuffer.
- **Lizenzen:** Verkaufe nur **eigene Designs** oder Modelle, deren Lizenz den Verkauf von Drucken ausdrücklich erlaubt. Details in Abschnitt 5a.
- **Kein „lebensmittelecht“:** Gedruckte Teile haben feine Rillen, in denen sich Keime halten können. Für Schubladen-Einsätze ist das unkritisch, solange nichts Unverpacktes darin liegt. Werben darfst du damit nicht.
- **Widerrufsrecht bei Maßanfertigung:** Bei Ware, die nach den Angaben des Kunden angefertigt wird, gilt das Widerrufsrecht in der Regel nicht (§ 312g Abs. 2 Nr. 1 BGB). Das muss in der Widerrufsbelehrung und auf der Produktseite klar stehen. Für Standardgrößen (z. B. Türhaken 40 mm) gilt das Widerrufsrecht normal.
- **Verpackungsgesetz:** Du bringst die Versandverpackung in Umlauf. Registrierung im LUCID-Register und Lizenzierung bei einem dualen System sind deshalb Pflicht.

---

## 5a. Fertige Modelle nutzen (MakerWorld, Printables)

> **Achtung Etsy:** Etsy verlangt seit Juni 2025 für 3D-Drucke **eigene Designs**, laut Berichten auch bei gekaufter Lizenz. Fertige Modelle aus diesem Abschnitt deshalb **nicht auf Etsy** verkaufen, nur später im eigenen Shop. Details: `docs/etsy-start.md`, Abschnitt 1.

Fertige Modelle sparen Entwicklungszeit. Verkaufen darfst du Drucke davon aber nur, wenn die **Lizenz des einzelnen Modells** das erlaubt. Die Lizenz steht auf der Modellseite, meist unter der Beschreibung. Recherche vom 3. Dezember 2026, Bedingungen vor der Nutzung auf der Plattform prüfen.

### Welche Lizenz erlaubt was?

| Lizenz | Drucke verkaufen? | Anpassen (z. B. nach Maß)? | Pflicht |
|---|---|---|---|
| **CC0** (gemeinfrei) | Ja | Ja | keine |
| **CC BY** | Ja | Ja | Urheber und Lizenz nennen |
| **CC BY-SA** | Ja | Ja, geänderte *Dateien* nur unter derselben Lizenz weitergeben | Urheber und Lizenz nennen |
| **CC BY-ND** | Ja | **Nein**, nur unverändert | Urheber und Lizenz nennen |
| **Alles mit „NC“** (z. B. CC BY-NC, CC BY-NC-SA) | **Nein** | – | – |
| **MakerWorld „Standard Digital File License“** und ähnliche Standardlizenzen | **Nein**, nur private Nutzung | – | – |

### Bezahlte Wege für Modelle ohne passende freie Lizenz

- **MakerWorld „Commercial License Membership“:** Du schließt bei einer Designerin oder einem Designer ein Abo ab und darfst dann Drucke der Modelle im Umfang des gewählten Abos verkaufen. Preis legt die Person selbst fest, meist monatlich.
- **Printables Store:** Manche Modelle gibt es mit Lizenz für den Verkauf, entweder mit Änderungen oder nur unverändert („no derivative“).
- Beides kostet laufend Geld. Erst nutzen, wenn ein Produkt nachweislich verkauft.

### Regeln für EinfachGehalten

1. **Lizenz sichern:** Beim Herunterladen die Modellseite als PDF oder Screenshot mit Datum speichern, in einem Ordner pro Produkt. Lizenzen können sich später ändern, dann hast du einen Nachweis.
2. **Urheber nennen**, wo die Lizenz es verlangt, z. B. auf der Produktseite: „Basiert auf ‚[Modellname]‘ von [Name], Lizenz CC BY 4.0, [Link]“.
3. **Nie die Dateien verkaufen oder weitergeben**, nur die Drucke.
4. **Keine fremden Marken und Figuren.** Auch wenn die Lizenz des Modells den Verkauf erlaubt: Modelle mit Logos, Spielfiguren oder Markennamen (z. B. „für IKEA …“) können Rechte Dritter verletzen, die die Lizenz nicht abdeckt.
5. **Haftung bleibt bei dir.** Wer verkauft, ist Hersteller, egal wer das Modell entworfen hat. Belastungstests also trotzdem selbst machen.

### Gute Mischung für EinfachGehalten

- **Einfache Teile** (Schuh-Stapelhilfe, Kabelclips, Schlüsselablage) mit freier Lizenz (CC0, CC BY) übernehmen. Das spart Zeit.
- **Das Kernprodukt** (Schubladen-Baukasten nach Maß) selbst entwerfen oder auf einem Modell mit CC BY bzw. CC BY-SA aufbauen, das Anpassungen erlaubt. Maßanfertigung ist der Grund, bei EinfachGehalten zu kaufen.
- **Achtung Konkurrenz:** Beliebte freie Modelle verkaufen viele andere auf Etsy und Kleinanzeigen auch. Bei reinen Kopien zählt nur der Preis. Abheben kannst du dich durch Maß, Auswahl, Belastungstests und Videos.

## 6. Startplan

| Woche | Druck und Entwicklung | Inhalte (siehe `docs/content-plan.md`) |
|---|---|---|
| **1** | Drucker einrichten, Testdrucke. Danach **K1 für die eigene Küche** entwerfen und drucken. | Vorher-Material filmen; erste Videos ohne Produkt (V1–V5) |
| **2** | K1 verbessern, **K2** dazu. Echte Druckzeiten und Filamentwerte notieren. | Druck-Zeitraffer, Vorher-nachher Schublade |
| **3** | **F1** (Türhaken) entwerfen, Belastungstest filmen. Daraus **B1** und **S1** ableiten. | „Hält das?“-Test, Klemm-Videos |
| **4** | Shop mit den 6 ⭐-Produkten öffnen, Produktseiten mit echten Werten | Auswertung nach Test-Plan (`docs/nische.md`, Abschnitt 6) |

Danach jede Woche höchstens **ein** neues Produkt, und nur, wenn die bisherigen laufen.
