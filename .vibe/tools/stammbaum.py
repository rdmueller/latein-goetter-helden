#!/usr/bin/env python3
"""Erzeugt den wachsenden Stammbaum der Götter und Helden als SVG.

Aufruf (im App-Ordner): python3 .vibe/tools/stammbaum.py
Schreibt src/images/stammbaum-<stufe>.svg für jede Stufe in STUFEN.
Regeln: 640 px breit, Schrift >= 24, Legende unten links, unten rechts frei (Lizenz-Badge).
Neue Figuren einer Stufe: dunkelrot; ältere: grau.
"""

from pathlib import Path

NEU = "#8b1e1e"
ALT = "#555555"
LINIE = "#777777"
HINTERGRUND = "#fbf8f1"
R = 40  # Radius der Attribut-Kreise


# --- Attribut-Symbole, jeweils um (0, 0) gezeichnet, passend in einen Kreis mit Radius 40 ---

def blitz():
    return ('<polygon points="6,-30 -14,4 0,4 -8,30 16,-6 2,-6 12,-30" '
            'fill="#f2c230" stroke="#6b5200" stroke-width="2" stroke-linejoin="round"/>')


def pfauenfeder():
    return ('<path d="M-14,30 Q-4,6 4,-8" fill="none" stroke="#3d6b35" stroke-width="3"/>'
            '<ellipse cx="6" cy="-14" rx="14" ry="18" fill="#2f8f83" transform="rotate(20 6 -14)"/>'
            '<ellipse cx="7" cy="-13" rx="8" ry="11" fill="#d9a520" transform="rotate(20 7 -13)"/>'
            '<ellipse cx="8" cy="-12" rx="4" ry="6" fill="#1f3c88" transform="rotate(20 8 -12)"/>')


def dreizack():
    return ('<g stroke="#1f4e79" stroke-width="4" fill="none" stroke-linecap="round">'
            '<line x1="0" y1="32" x2="0" y2="-14"/>'
            '<path d="M-16,-26 L-16,-12 Q-16,-4 0,-4 Q16,-4 16,-12 L16,-26"/>'
            '<line x1="0" y1="-30" x2="0" y2="-10"/></g>'
            '<g fill="#1f4e79"><polygon points="-21,-24 -16,-34 -11,-24"/>'
            '<polygon points="-5,-28 0,-38 5,-28"/><polygon points="11,-24 16,-34 21,-24"/></g>')


def kerberos():
    teile = []
    for dx, dy in ((-18, 6), (0, -8), (18, 6)):
        teile.append(
            f'<g transform="translate({dx} {dy})">'
            '<polygon points="-9,-6 -6,-17 -1,-8" fill="#3a3a3a"/>'
            '<polygon points="9,-6 6,-17 1,-8" fill="#3a3a3a"/>'
            '<circle r="10" fill="#4a4a4a"/>'
            '<ellipse cx="0" cy="6" rx="5" ry="4" fill="#4a4a4a"/>'
            '<circle cx="-4" cy="-2" r="2" fill="#f2c230"/><circle cx="4" cy="-2" r="2" fill="#f2c230"/></g>')
    return "".join(teile)


def aehre():
    koerner = []
    for i, y in enumerate(range(-26, 10, 8)):
        seite = -1 if i % 2 == 0 else 1
        koerner.append(f'<ellipse cx="{seite * 6}" cy="{y}" rx="5" ry="8" fill="#d9a520" '
                       f'stroke="#8a6410" stroke-width="1.5" transform="rotate({seite * 25} {seite * 6} {y})"/>')
    return ('<line x1="0" y1="34" x2="0" y2="-30" stroke="#8a6410" stroke-width="3"/>' + "".join(koerner))


def flamme():
    return ('<path d="M0,-32 C14,-14 20,0 14,16 C10,26 -10,26 -14,16 C-20,0 -10,-8 -6,-18 C-4,-8 2,-6 0,-32 Z" '
            'fill="#e8742a" stroke="#8a3a0a" stroke-width="2"/>'
            '<path d="M0,-6 C8,4 8,14 4,20 C2,24 -4,24 -6,20 C-9,12 -4,6 0,-6 Z" fill="#f7d046"/>'
            '<rect x="-20" y="26" width="40" height="6" rx="2" fill="#6b4a2a"/>')


def sichel():
    return ('<path d="M-22,-18 A28,28 0 1,0 24,-4 A20,20 0 1,1 -22,-18 Z" fill="#9aa0a6" stroke="#4a4f55" '
            'stroke-width="2"/><line x1="-6" y1="10" x2="-20" y2="32" stroke="#6b4a2a" stroke-width="6" '
            'stroke-linecap="round"/>')


def stein_im_tuch():
    return ('<ellipse cx="0" cy="4" rx="22" ry="26" fill="#9a9a9a" stroke="#555" stroke-width="2"/>'
            '<path d="M-22,0 Q0,14 22,0 L22,12 Q0,26 -22,12 Z" fill="#e8e0c8" stroke="#8a7f60" stroke-width="1.5"/>'
            '<path d="M-20,-10 Q0,2 20,-10" fill="none" stroke="#8a7f60" stroke-width="1.5"/>')


SYMBOLE = {
    "blitz": blitz, "pfauenfeder": pfauenfeder, "dreizack": dreizack, "kerberos": kerberos,
    "aehre": aehre, "flamme": flamme, "sichel": sichel, "stein": stein_im_tuch,
}


def figur(x, y, name, symbol, farbe):
    """Kreis mit Attribut-Symbol, darunter der römische Name."""
    return (f'<g><circle cx="{x}" cy="{y}" r="{R}" fill="#ffffff" stroke="{farbe}" stroke-width="4"/>'
            f'<g transform="translate({x} {y})">{SYMBOLE[symbol]()}</g>'
            f'<text x="{x}" y="{y + R + 32}" text-anchor="middle" font-size="26" font-weight="bold" '
            f'fill="{farbe}">{name}</text></g>')


def linie(x1, y1, x2, y2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{LINIE}" stroke-width="3"/>'


# --- Stufen: jede Stufe ist eine eigene Datei; spätere Stufen bauen die früheren nach ---

def stufe_1():
    """Seite 1.1: Sāturnus und Ops mit ihren sechs Kindern."""
    teile = []
    # Eltern
    teile.append(linie(200, 70, 440, 70))
    teile.append(linie(320, 70, 320, 175))
    teile.append(figur(200, 70, "Sāturnus", "sichel", ALT))
    teile.append(figur(440, 70, "Ops", "stein", ALT))
    # Kinder in zwei Reihen, verbunden über eine Linie am linken Rand
    xs = (107, 320, 533)
    teile.append(linie(24, 175, 533, 175))
    teile.append(linie(24, 175, 24, 365))
    teile.append(linie(24, 365, 533, 365))
    for x in xs:
        teile.append(linie(x, 175, x, 205))
        teile.append(linie(x, 365, x, 395))
    reihe_1 = (("Iuppiter", "blitz"), ("Iūnō", "pfauenfeder"), ("Neptūnus", "dreizack"))
    reihe_2 = (("Plūtō", "kerberos"), ("Cerēs", "aehre"), ("Vesta", "flamme"))
    for x, (name, symbol) in zip(xs, reihe_1):
        teile.append(figur(x, 245, name, symbol, NEU))
    for x, (name, symbol) in zip(xs, reihe_2):
        teile.append(figur(x, 435, name, symbol, NEU))
    hoehe = 620
    legende = (f'<text x="16" y="{hoehe - 52}" font-size="24" fill="#333">Linien: Eltern und Kinder</text>'
               f'<text x="16" y="{hoehe - 20}" font-size="24" fill="{NEU}">dunkelrot: neu auf dieser Seite</text>')
    return hoehe, "".join(teile) + legende, (
        "Stammbaum: Sāturnus und Ops, darunter ihre sechs Kinder Iuppiter, Iūnō, Neptūnus, Plūtō, Cerēs und Vesta, "
        "jedes mit seinem Attribut")


STUFEN = {1: stufe_1}


def svg(hoehe, inhalt, titel):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 {hoehe}" width="640" height="{hoehe}" '
            f'font-family="Georgia, \'Times New Roman\', serif" role="img">'
            f'<title>{titel}</title>'
            f'<rect width="640" height="{hoehe}" fill="{HINTERGRUND}"/>{inhalt}</svg>\n')


def main():
    ziel = Path(__file__).resolve().parents[2] / "src" / "images"
    ziel.mkdir(parents=True, exist_ok=True)
    for nummer, stufe in STUFEN.items():
        hoehe, inhalt, titel = stufe()
        (ziel / f"stammbaum-{nummer}.svg").write_text(svg(hoehe, inhalt, titel), encoding="utf-8")
        print(f"src/images/stammbaum-{nummer}.svg")


if __name__ == "__main__":
    main()
