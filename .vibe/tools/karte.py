#!/usr/bin/env python3
"""Erzeugt die wachsende Sagen-Karte als SVG (schematisch, nicht maßstäblich).

Aufruf (im App-Ordner): python3 .vibe/tools/karte.py
Schreibt src/images/karte-<stufe>.svg. Küsten grob nach Längen- und Breitengraden, Orte nach der Sage.
Regeln: 640 px breit, Schrift >= 24, Legende unten links, unten rechts frei (Lizenz-Badge).
Die Wege zeigen keine Nummern und keine Stationsnamen: Übungen fragen die Reihenfolge der Stationen ab.
"""

from pathlib import Path

LON0, LON1, LAT0, LAT1 = 7.0, 31.0, 30.5, 45.0
BREITE = 640
KX = BREITE / (LON1 - LON0)
KY = KX / 0.788  # cos(38°)
KARTE_H = round((LAT1 - LAT0) * KY)
MEER = "#cfe3ef"
LAND = "#eadfc4"
KUESTE = "#8a7f60"
ODYSSEUS = "#1f4e79"
AENEAS = "#8b1e1e"
GRIECHEN = "#555555"


def p(lon, lat):
    return round((lon - LON0) * KX, 1), round((LAT1 - lat) * KY, 1)


def flaeche(punkte):
    return '<polygon points="' + " ".join(f"{x},{y}" for x, y in (p(*q) for q in punkte)) + \
        f'" fill="{LAND}" stroke="{KUESTE}" stroke-width="1.5"/>'


LAENDER = [
    # Italien mit Alpenrand
    [(7, 45), (7, 44.0), (8.5, 44.4), (10.1, 43.9), (11.0, 42.5), (12.4, 41.7), (13.7, 41.2), (15.0, 40.2),
     (16.0, 39.5), (15.6, 38.0), (16.6, 38.0), (17.0, 39.0), (17.2, 40.4), (18.5, 40.2), (16.0, 41.9), (14.2, 42.4),
     (13.6, 43.5), (12.3, 44.2), (13.8, 45.0)],
    # Sizilien
    [(12.4, 38.1), (15.6, 38.3), (15.1, 36.7), (12.5, 37.6)],
    # Sardinien
    [(8.4, 41.1), (9.6, 41.0), (9.7, 39.2), (8.5, 38.9), (8.4, 40.0)],
    # Balkan und Griechenland
    [(13.8, 45.0), (15.2, 44.2), (17.4, 43.0), (19.4, 41.8), (20.0, 39.6), (21.1, 38.3), (21.6, 37.0), (22.4, 36.4),
     (23.2, 36.4), (23.0, 37.5), (24.0, 38.0), (22.9, 38.9), (23.3, 39.7), (22.5, 40.5), (23.8, 40.5),
     (26.0, 40.8), (28.0, 41.3), (29.0, 41.2), (29.5, 45.0)],
    # Kleinasien
    [(31, 41.1), (29.1, 41.0), (27.5, 40.4), (26.6, 40.3), (26.1, 39.9), (26.2, 39.4), (26.8, 38.6), (27.3, 37.0),
     (28.5, 36.6), (30.5, 36.5), (31, 36.6)],
    # Ithaka (Insel)
    [(20.55, 38.55), (20.75, 38.5), (20.7, 38.3), (20.6, 38.35)],
    # Kreta
    [(23.5, 35.5), (24.5, 35.6), (26.3, 35.3), (26.0, 35.0), (24.5, 35.1), (23.6, 35.2)],
    # Nordafrika
    [(7, 37.0), (9.8, 37.3), (11.1, 37.0), (11.0, 35.6), (10.2, 34.0), (11.5, 33.2), (15.2, 32.3), (19.0, 30.5),
     (7, 30.5)],
    [(19.0, 30.5), (20.0, 31.2), (20.2, 32.4), (22.0, 32.9), (25.0, 31.6), (29.0, 31.0), (31, 31.3), (31, 30.5)],
]

ORTE = {
    "Olymp": (22.35, 40.08), "Sparta": (22.43, 37.07), "Troja": (26.24, 39.96), "Ithaka": (20.7, 38.4),
    "Karthago": (10.3, 36.85), "Latium": (12.5, 41.7), "Rom": (12.5, 41.9), "Kreta": (24.9, 35.25),
}

# Lage der Beschriftung relativ zum Punkt: (dx, dy, text-anchor)
BESCHRIFTUNG = {
    "Olymp": (-12, -10, "end"), "Sparta": (-12, 22, "end"), "Troja": (12, -10, "start"),
    "Ithaka": (-14, 8, "end"), "Karthago": (0, 34, "middle"), "Latium": (-14, 30, "end"),
    "Rom": (12, -8, "start"), "Kreta": (0, 40, "middle"),
}

# Wege als Folgen von Punkten (Längen- und Breitengrade), ohne Stationsnamen
WEG_GRIECHEN = [(22.6, 38.4), (24.2, 38.9), (25.4, 39.6), (26.0, 39.9)]
WEG_ODYSSEUS = [(26.0, 39.8), (25.0, 38.6), (23.5, 36.0), (21.5, 35.2), (16.0, 33.8), (13.4, 34.6), (12.3, 36.8),
                (13.2, 38.7), (13.0, 41.0), (14.0, 41.5), (15.2, 38.6), (16.0, 37.2), (18.0, 37.6),
                (19.2, 39.3), (20.4, 38.6)]
WEG_AENEAS = [(26.0, 39.6), (25.3, 37.4), (24.6, 35.8), (21.0, 36.4), (15.8, 36.3), (12.3, 37.3), (10.9, 36.9),
              (12.0, 37.9), (14.0, 39.6), (12.4, 41.4)]


def weg(punkte, farbe, strich):
    d = "M" + " L".join(f"{x},{y}" for x, y in (p(*q) for q in punkte))
    ende = p(*punkte[-1])
    vor = p(*punkte[-2])
    return (f'<path d="{d}" fill="none" stroke="{farbe}" stroke-width="4" stroke-linejoin="round" '
            f'stroke-dasharray="{strich}"/>' + pfeil(vor, ende, farbe))


def pfeil(a, b, farbe):
    import math
    w = math.atan2(b[1] - a[1], b[0] - a[0])
    l, s = 16, 8
    x1, y1 = b[0] - l * math.cos(w) + s * math.sin(w), b[1] - l * math.sin(w) - s * math.cos(w)
    x2, y2 = b[0] - l * math.cos(w) - s * math.sin(w), b[1] - l * math.sin(w) + s * math.cos(w)
    return f'<polygon points="{b[0]},{b[1]} {x1:.1f},{y1:.1f} {x2:.1f},{y2:.1f}" fill="{farbe}"/>'


def ort(name, farbe="#222", fett=False):
    x, y = p(*ORTE[name])
    dx, dy, anker = BESCHRIFTUNG[name]
    gewicht = ' font-weight="bold"' if fett else ""
    zeichen = (f'<polygon points="{x},{y - 10} {x - 9},{y + 7} {x + 9},{y + 7}" fill="#6b5530"/>' if name == "Olymp"
               else f'<circle cx="{x}" cy="{y}" r="7" fill="{farbe}" stroke="#fff" stroke-width="2"/>')
    return (zeichen + f'<text x="{x + dx}" y="{y + dy}" text-anchor="{anker}" font-size="26"{gewicht} fill="{farbe}" '
            f'stroke="#ffffff" stroke-width="5" paint-order="stroke">{name}</text>')


TIBER = [(13.0, 42.9), (12.7, 42.4), (12.5, 41.9), (12.25, 41.73)]


def fluss(punkte):
    d = "M" + " L".join(f"{x},{y}" for x, y in (p(*q) for q in punkte))
    return f'<path d="{d}" fill="none" stroke="#4a86b8" stroke-width="3"/>'


def karte(orte, wege, legende, neu=(), tiber=False):
    teile = [f'<rect width="{BREITE}" height="{KARTE_H}" fill="{MEER}"/>']
    teile += [flaeche(l) for l in LAENDER]
    if tiber:
        teile.append(fluss(TIBER))
    teile += wege
    teile += [ort(o, "#8b1e1e" if o in neu else "#222", o in neu) for o in orte]
    hoehe = KARTE_H + 40 + 34 * len(legende)
    teile.append(f'<rect y="{KARTE_H}" width="{BREITE}" height="{hoehe - KARTE_H}" fill="#fbf8f1"/>')
    for i, (text, farbe, strich) in enumerate(legende):
        y = KARTE_H + 34 + 34 * i
        if strich is None:
            teile.append(f'<text x="16" y="{y}" font-size="24" fill="{farbe}">{text}</text>')
        else:
            teile.append(f'<line x1="16" y1="{y - 8}" x2="64" y2="{y - 8}" stroke="{farbe}" stroke-width="4" '
                         f'stroke-dasharray="{strich}"/><text x="76" y="{y}" font-size="24" fill="{farbe}">{text}</text>')
    return hoehe, "".join(teile)


HINWEIS = ("Sagen-Karte, nicht maßstäblich", "#333", None)
L_GRIECHEN = ("Fahrt der Griechen nach Troja", GRIECHEN, "2 6")
L_ODYSSEUS = ("Irrfahrt des Odysseus (Sage)", ODYSSEUS, "12 8")
L_AENEAS = ("Reise des Aeneas (Sage)", AENEAS, "none")


def stufe_1():
    hoehe, inhalt = karte(["Olymp", "Sparta", "Troja"], [weg(WEG_GRIECHEN, GRIECHEN, "2 6")],
                          [L_GRIECHEN, HINWEIS], neu=("Troja", "Sparta"))
    return hoehe, inhalt, ("Schematische Karte von Italien, Griechenland und Kleinasien. Markiert sind der Olymp, "
                           "Sparta und Troja. Eine gepunktete Linie führt von Griechenland übers Meer nach Troja.")


def stufe_2():
    hoehe, inhalt = karte(["Olymp", "Sparta", "Troja", "Ithaka"],
                          [weg(WEG_ODYSSEUS, ODYSSEUS, "12 8")], [L_ODYSSEUS, HINWEIS], neu=("Ithaka",))
    return hoehe, inhalt, ("Schematische Karte. Eine blaue gestrichelte Linie führt von Troja in einem weiten Bogen "
                           "über das Meer, an Afrika, Sizilien und Italien vorbei, nach Ithaka.")


def stufe_3():
    hoehe, inhalt = karte(["Olymp", "Troja", "Ithaka", "Kreta", "Karthago", "Latium"],
                          [weg(WEG_ODYSSEUS, "#9fb6cc", "12 8"), weg(WEG_AENEAS, AENEAS, "none")],
                          [L_AENEAS, ("blass: Irrfahrt des Odysseus", "#5a7a99", None), HINWEIS],
                          neu=("Kreta", "Karthago", "Latium"))
    return hoehe, inhalt, ("Schematische Karte. Eine rote Linie führt von Troja über Kreta und Sizilien nach Karthago "
                           "in Afrika und von dort über Sizilien nach Latium in Italien. Blass dahinter die Irrfahrt "
                           "des Odysseus.")


def stufe_4():
    hoehe, inhalt = karte(["Olymp", "Troja", "Ithaka", "Kreta", "Karthago", "Latium", "Rom"],
                          [weg(WEG_ODYSSEUS, "#9fb6cc", "12 8"), weg(WEG_AENEAS, "#d9a0a0", "none")],
                          [("blass: Irrfahrt des Odysseus und Reise des Aeneas", "#555", None),
                           ("blaue Linie: der Fluss Tiber", "#4a86b8", None), HINWEIS], neu=("Rom",), tiber=True)
    return hoehe, inhalt, ("Schematische Karte mit allen Stationen: Olymp, Troja, Ithaka, Kreta, Karthago und Latium, "
                           "blass die Wege von Odysseus und Aeneas. Neu und rot markiert: Rom in Latium, am Fluss Tiber.")


STUFEN = {1: stufe_1, 2: stufe_2, 3: stufe_3, 4: stufe_4}


def main():
    ziel = Path(__file__).resolve().parents[2] / "src" / "images"
    for nummer, stufe in STUFEN.items():
        hoehe, inhalt, titel = stufe()
        text = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {BREITE} {hoehe}" width="{BREITE}" '
                f'height="{hoehe}" font-family="Georgia, \'Times New Roman\', serif" role="img"><title>{titel}</title>'
                f'{inhalt}</svg>\n')
        (ziel / f"karte-{nummer}.svg").write_text(text, encoding="utf-8")
        print(f"src/images/karte-{nummer}.svg")


if __name__ == "__main__":
    main()
