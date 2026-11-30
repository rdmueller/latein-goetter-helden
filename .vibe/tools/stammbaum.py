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
    """Drei Hundeköpfe im Profil mit langer Schnauze und Hängeohr."""
    teile = []
    for dx, dy in ((-15, 12), (0, -12), (15, 12)):
        teile.append(
            f'<g transform="translate({dx} {dy}) scale(1.25)">'
            '<path d="M-8,-8 Q0,-14 6,-8 L16,-3 Q18,2 14,4 L4,5 Q0,10 -6,8 Q-12,4 -10,-2 Z" fill="#4a4a4a"/>'
            '<path d="M-6,-8 Q-12,-4 -10,6 Q-6,2 -3,-5 Z" fill="#2a2a2a"/>'
            '<circle cx="3" cy="-5" r="1.8" fill="#f2c230"/><circle cx="16" cy="0" r="1.6" fill="#111"/></g>')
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
    """Sichel: gebogene Klinge mit Holzgriff."""
    return ('<path d="M-4,18 C-30,4 -26,-30 6,-30 C24,-30 30,-16 28,-10 C20,-22 -12,-24 -12,-2 C-12,8 -8,14 -4,18 Z" '
            'fill="#b8bec4" stroke="#4a4f55" stroke-width="2"/>'
            '<line x1="-4" y1="16" x2="8" y2="34" stroke="#6b4a2a" stroke-width="7" stroke-linecap="round"/>')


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
            f'<text x="{x}" y="{y + R + 34}" text-anchor="middle" font-size="30" font-weight="bold" '
            f'fill="{farbe}">{name}</text></g>')


def linie(x1, y1, x2, y2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{LINIE}" stroke-width="3"/>'


# --- Stufen: jede Stufe ist eine eigene Datei; spätere Stufen bauen die früheren nach ---

def stufe_1():
    """Seite 1.1: Saturn und Ops mit ihren sechs Kindern, nach dem Alter (Hesiod): Vesta älteste, Jupiter jüngster."""
    teile = []
    teile.append(linie(200, 70, 440, 70))
    teile.append(linie(320, 70, 320, 180))
    teile.append(figur(200, 70, "Saturn", "sichel", NEU))
    teile.append(figur(440, 70, "Ops", "stein", NEU))
    xs = (107, 320, 533)
    teile.append(linie(24, 180, 533, 180))
    teile.append(linie(24, 180, 24, 380))
    teile.append(linie(24, 380, 533, 380))
    for x in xs:
        teile.append(linie(x, 180, x, 210))
        teile.append(linie(x, 380, x, 410))
    reihe_1 = (("Vesta", "flamme"), ("Ceres", "aehre"), ("Juno", "pfauenfeder"))
    reihe_2 = (("Pluto", "kerberos"), ("Neptun", "dreizack"), ("Jupiter", "blitz"))
    for x, (name, symbol) in zip(xs, reihe_1):
        teile.append(figur(x, 250, name, symbol, NEU))
    for x, (name, symbol) in zip(xs, reihe_2):
        teile.append(figur(x, 450, name, symbol, NEU))
    hoehe = 650
    legende = (f'<text x="16" y="{hoehe - 56}" font-size="26" fill="#333">Linien: Eltern und Kinder</text>'
               f'<text x="16" y="{hoehe - 20}" font-size="26" fill="{NEU}">dunkelrot: neu auf dieser Seite</text>')
    return hoehe, "".join(teile) + legende, (
        "Stammbaum: Saturn und Ops, darunter ihre sechs Kinder vom ältesten zum jüngsten: Vesta, Ceres, Juno, Pluto, "
        "Neptun und Jupiter, jedes mit seinem Attribut")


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
