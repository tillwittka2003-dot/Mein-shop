#!/usr/bin/env python3
"""EinfachGehalten Schubladen-Baukasten: erzeugt passende Boxen für eine Schublade als STL.

Beispiel (Schublade innen 40 x 50 x 7 cm):
    python3 generator.py --breite 400 --tiefe 500 --hoehe 70 --layout "2,1,1/1,1,1,1"

Alle Maße in Millimetern. --layout beschreibt die Reihen von vorne nach hinten,
getrennt durch "/". Jede Reihe ist eine Liste relativer Breiten, getrennt durch ",".
"2,1,1" heißt: eine doppelt so breite Box und zwei schmale Boxen nebeneinander.

Benötigt: pip install manifold3d trimesh matplotlib
"""
import argparse
import json
import math
from pathlib import Path

import manifold3d as mf
import numpy as np
import trimesh

PETG_DICHTE = 1.27  # g/cm³
mf.set_circular_segments(48)


def parse_layout(text):
    reihen = []
    for teil in text.split("/"):
        werte = [float(x) for x in teil.split(",") if x.strip()]
        if not werte or any(w <= 0 for w in werte):
            raise SystemExit(f"Ungültige Reihe im Layout: '{teil}'")
        reihen.append(werte)
    return reihen


def abgerundetes_rechteck(breite, tiefe, radius):
    radius = max(0.0, min(radius, breite / 2 - 0.01, tiefe / 2 - 0.01))
    kern = mf.CrossSection.square((breite - 2 * radius, tiefe - 2 * radius), center=True)
    if radius == 0:
        return kern
    return kern.offset(radius, mf.JoinType.Round)


def box(breite, tiefe, hoehe, wand, boden, radius):
    aussen = abgerundetes_rechteck(breite, tiefe, radius)
    innen = aussen.offset(-wand, mf.JoinType.Round)
    koerper = aussen.extrude(hoehe)
    hohlraum = innen.extrude(hoehe).translate((0, 0, boden))
    ergebnis = koerper - hohlraum
    # Box auf die Druckplatte setzen (z = 0) und in den positiven Bereich schieben
    return ergebnis.translate((breite / 2, tiefe / 2, 0))


def als_trimesh(manifold):
    mesh = manifold.to_mesh()
    verts = np.asarray(mesh.vert_properties)[:, :3]
    faces = np.asarray(mesh.tri_verts)
    return trimesh.Trimesh(vertices=verts, faces=faces, process=True)


def platten_packen(boxen, bett):
    """Einfache Verteilung auf Druckplatten: Boxen nebeneinander, solange sie passen."""
    platten = []
    for b in sorted(boxen, key=lambda x: (-x["tiefe"], -x["breite"])):
        for p in platten:
            if p["breite"] + 5 + b["breite"] <= bett and b["tiefe"] <= bett:
                p["breite"] += 5 + b["breite"]
                p["boxen"].append(b["name"])
                break
        else:
            platten.append({"breite": b["breite"], "boxen": [b["name"]]})
    return [p["boxen"] for p in platten]


def vorschau(boxen, args, pfad):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch, Rectangle

    fig, ax = plt.subplots(figsize=(6, 6 * args.tiefe / args.breite + 0.6), dpi=150)
    ax.add_patch(Rectangle((0, 0), args.breite, args.tiefe, fill=False, lw=2, ec="#333333"))
    for b in boxen:
        ax.add_patch(FancyBboxPatch((b["x"], b["y"]), b["breite"], b["tiefe"],
                                    boxstyle=f"round,pad=0,rounding_size={min(args.radius, 8)}",
                                    fc="#cfe3d8", ec="#2f6b4f", lw=1.2))
        ax.text(b["x"] + b["breite"] / 2, b["y"] + b["tiefe"] / 2,
                f"{b['nr']}\n{b['breite']:.1f} × {b['tiefe']:.1f}",
                ha="center", va="center", fontsize=8, color="#1d3b2c")
    ax.text(args.breite / 2, -18, "VORNE (Griff)", ha="center", va="top", fontsize=9, color="#555555")
    ax.set_xlim(-10, args.breite + 10)
    ax.set_ylim(-40, args.tiefe + 10)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(f"Schublade innen {args.breite:g} × {args.tiefe:g} × {args.hoehe:g} mm, "
                 f"Boxen {boxen[0]['hoehe']:g} mm hoch", fontsize=10)
    fig.tight_layout()
    fig.savefig(pfad)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser(description="EinfachGehalten Schubladen-Baukasten")
    ap.add_argument("--breite", type=float, required=True, help="Innenbreite der Schublade (mm, links-rechts)")
    ap.add_argument("--tiefe", type=float, required=True, help="Innentiefe der Schublade (mm, vorne-hinten)")
    ap.add_argument("--hoehe", type=float, required=True, help="Innenhöhe der Schublade (mm)")
    ap.add_argument("--layout", default="2,1,1/1,1,1,1", help="Reihen von vorne nach hinten, z. B. '2,1,1/1,1,1,1'")
    ap.add_argument("--spiel", type=float, default=1.0, help="Luft zur Schubladenwand je Seite (mm)")
    ap.add_argument("--luecke", type=float, default=0.5, help="Luft zwischen zwei Boxen (mm)")
    ap.add_argument("--hoehe-abzug", type=float, default=10.0, help="So viel niedriger als die Schublade (mm)")
    ap.add_argument("--wand", type=float, default=1.6, help="Wandstärke (mm), 1,6 = 4 Linien bei 0,4-mm-Düse")
    ap.add_argument("--boden", type=float, default=1.2, help="Bodenstärke (mm)")
    ap.add_argument("--radius", type=float, default=4.0, help="Eckenradius außen (mm)")
    ap.add_argument("--bett", type=float, default=250.0, help="Größte druckbare Länge (mm), P2S: 256, mit Rand 250")
    ap.add_argument("--name", default="schublade", help="Präfix für die Dateinamen")
    ap.add_argument("--out", default="ausgabe", help="Ausgabeordner")
    args = ap.parse_args()

    reihen = parse_layout(args.layout)
    nutz_b = args.breite - 2 * args.spiel
    nutz_t = args.tiefe - 2 * args.spiel
    hoehe = args.hoehe - args.hoehe_abzug
    if hoehe < 15:
        raise SystemExit(f"Boxen wären nur {hoehe:.1f} mm hoch. --hoehe-abzug verkleinern.")

    zellen_t = nutz_t / len(reihen)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    boxen, fehler = [], []
    y = args.spiel
    for r, reihe in enumerate(reihen, start=1):
        x = args.spiel
        summe = sum(reihe)
        for s, anteil in enumerate(reihe, start=1):
            zelle_b = nutz_b * anteil / summe
            b = round(zelle_b - args.luecke, 2)
            t = round(zellen_t - args.luecke, 2)
            nr = f"R{r}-{s}"
            if max(b, t) > args.bett:
                fehler.append(f"{nr}: {b:.1f} × {t:.1f} mm ist größer als {args.bett:g} mm. "
                              f"Mehr Reihen oder Boxen pro Reihe im Layout wählen.")
            boxen.append({"nr": nr, "x": x + args.luecke / 2, "y": y + args.luecke / 2,
                          "breite": b, "tiefe": t, "hoehe": hoehe})
            x += zelle_b
        y += zellen_t

    if fehler:
        raise SystemExit("Passt nicht auf die Druckplatte:\n  " + "\n  ".join(fehler))

    gesamt_g = 0.0
    for b in boxen:
        modell = box(b["breite"], b["tiefe"], b["hoehe"], args.wand, args.boden, args.radius)
        if modell.status() != mf.Error.NoError:
            raise SystemExit(f"Geometriefehler bei {b['nr']}: {modell.status()}")
        tm = als_trimesh(modell)
        if not tm.is_watertight:
            raise SystemExit(f"{b['nr']} ist nicht geschlossen.")
        b["name"] = f"{args.name}_{b['nr']}_{b['breite']:g}x{b['tiefe']:g}x{b['hoehe']:g}.stl"
        tm.export(out / b["name"])
        b["volumen_cm3"] = round(modell.volume() / 1000, 1)
        b["gewicht_petg_g"] = round(b["volumen_cm3"] * PETG_DICHTE, 0)
        gesamt_g += b["gewicht_petg_g"]

    platten = platten_packen(boxen, args.bett)
    vorschau(boxen, args, out / f"{args.name}_vorschau.png")

    info = {
        "schublade_innen_mm": [args.breite, args.tiefe, args.hoehe],
        "layout": args.layout,
        "einstellungen": {k: getattr(args, k) for k in ("spiel", "luecke", "hoehe_abzug", "wand", "boden", "radius")},
        "boxen": [{k: b[k] for k in ("nr", "name", "breite", "tiefe", "hoehe", "volumen_cm3", "gewicht_petg_g")}
                  for b in boxen],
        "gewicht_gesamt_petg_g": round(gesamt_g, 0),
        "druckplatten": platten,
    }
    (out / f"{args.name}_info.json").write_text(json.dumps(info, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"{len(boxen)} Boxen, je {hoehe:g} mm hoch, zusammen ca. {gesamt_g:.0f} g PETG")
    for b in boxen:
        print(f"  {b['nr']}: {b['breite']:g} × {b['tiefe']:g} mm, ca. {b['gewicht_petg_g']:.0f} g -> {b['name']}")
    print(f"Druckplatten: {len(platten)}")
    for i, p in enumerate(platten, start=1):
        print(f"  Platte {i}: {', '.join(p)}")


if __name__ == "__main__":
    main()
