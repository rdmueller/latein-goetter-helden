#!/usr/bin/env python3
"""Erzeugt den wachsenden Stammbaum der Götter und Helden als SVG.

Aufruf (im App-Ordner): python3 .vibe/tools/stammbaum.py
Schreibt src/images/<name>.svg für jeden Eintrag in DATEIEN (Stammbaum-Stufen und Helden-Tafel).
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


def eule():
    return ('<ellipse cx="0" cy="6" rx="20" ry="26" fill="#8a6a45" stroke="#4a3520" stroke-width="2"/>'
            '<polygon points="-18,-14 -12,-30 -6,-16" fill="#8a6a45"/><polygon points="18,-14 12,-30 6,-16" fill="#8a6a45"/>'
            '<circle cx="-8" cy="-6" r="8" fill="#fff"/><circle cx="8" cy="-6" r="8" fill="#fff"/>'
            '<circle cx="-8" cy="-6" r="4" fill="#111"/><circle cx="8" cy="-6" r="4" fill="#111"/>'
            '<polygon points="-3,2 3,2 0,9" fill="#d9a520"/>')


def helm():
    return ('<line x1="22" y1="-34" x2="-20" y2="34" stroke="#6b4a2a" stroke-width="4"/>'
            '<polygon points="22,-34 18,-24 26,-26" fill="#777"/>'
            '<path d="M-20,14 Q-22,-18 0,-20 Q22,-18 20,14 L10,14 L10,0 L-10,0 L-10,14 Z" fill="#c9a227" '
            'stroke="#6b5200" stroke-width="2"/>'
            '<path d="M-16,-20 Q0,-42 18,-22 Q2,-30 -16,-20 Z" fill="#b22222"/>')


def leier():
    return ('<path d="M-16,24 Q-26,-6 -14,-30 M16,24 Q26,-6 14,-30" fill="none" stroke="#8a6410" stroke-width="5" '
            'stroke-linecap="round"/><line x1="-18" y1="-22" x2="18" y2="-22" stroke="#8a6410" stroke-width="4"/>'
            '<rect x="-18" y="20" width="36" height="8" rx="3" fill="#8a6410"/>'
            '<g stroke="#555" stroke-width="1.5"><line x1="-8" y1="-22" x2="-8" y2="20"/><line x1="0" y1="-22" '
            'x2="0" y2="20"/><line x1="8" y1="-22" x2="8" y2="20"/></g>')


def bogen():
    return ('<path d="M-6,-32 Q26,0 -6,32" fill="none" stroke="#6b4a2a" stroke-width="5"/>'
            '<line x1="-6" y1="-32" x2="-6" y2="32" stroke="#555" stroke-width="1.5"/>'
            '<line x1="-26" y1="0" x2="24" y2="0" stroke="#333" stroke-width="3"/>'
            '<polygon points="28,0 18,-6 18,6" fill="#333"/><polygon points="-26,0 -32,-6 -22,0 -32,6" fill="#b22222"/>')


def fluegelhut():
    return ('<ellipse cx="0" cy="10" rx="30" ry="8" fill="#6d7b8a" stroke="#333" stroke-width="2"/>'
            '<path d="M-14,8 Q-14,-12 0,-12 Q14,-12 14,8 Z" fill="#6d7b8a" stroke="#333" stroke-width="2"/>'
            '<path d="M-14,0 Q-30,-6 -34,-22 Q-24,-14 -14,-12 Z M14,0 Q30,-6 34,-22 Q24,-14 14,-12 Z" fill="#fff" '
            'stroke="#555" stroke-width="1.5"/>')


def hammer():
    return ('<path d="M-26,14 L26,14 L20,24 L-20,24 Z M-14,24 L14,24 L10,32 L-10,32 Z" fill="#555"/>'
            '<path d="M-26,14 Q-30,6 -18,6 L18,6 L18,14 Z" fill="#555"/>'
            '<line x1="-10" y1="0" x2="16" y2="-28" stroke="#6b4a2a" stroke-width="5" stroke-linecap="round"/>'
            '<rect x="-22" y="-10" width="22" height="12" rx="2" fill="#333" transform="rotate(-48 -11 -4)"/>')


def muschel():
    rippen = "".join(f'<line x1="0" y1="22" x2="{x}" y2="-18" stroke="#c98a6a" stroke-width="2"/>'
                     for x in (-24, -12, 0, 12, 24))
    return ('<path d="M0,22 L-30,-8 Q-20,-30 0,-30 Q20,-30 30,-8 Z" fill="#f4d3c0" stroke="#a0604a" '
            'stroke-width="2"/>' + rippen + '<rect x="-8" y="20" width="16" height="8" rx="2" fill="#f4d3c0" '
            'stroke="#a0604a" stroke-width="2"/>')


def traube():
    punkte = ((-12, -6), (0, -6), (12, -6), (-6, 6), (6, 6), (-12, 6), (12, 6), (0, 18), (-6, 30) , (6, 18))
    beeren = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#6a2c70" stroke="#3a0c40" stroke-width="1"/>'
                     for x, y in punkte[:9])
    return ('<path d="M0,-14 L0,-30 M0,-24 Q14,-36 24,-24 Q12,-18 0,-24" fill="#3d6b35" stroke="#3d6b35" '
            'stroke-width="3"/>' + beeren)


def mensch():
    return ('<circle cx="0" cy="-12" r="12" fill="#7a6a5a"/>'
            '<path d="M-22,30 Q-22,4 0,4 Q22,4 22,30 Z" fill="#7a6a5a"/>')


def schiff():
    return ('<path d="M-30,10 L30,10 L20,26 L-20,26 Z" fill="#6b4a2a"/>'
            '<line x1="0" y1="10" x2="0" y2="-30" stroke="#333" stroke-width="3"/>'
            '<path d="M2,-28 L24,4 L2,4 Z" fill="#f4ecd8" stroke="#8a7f60" stroke-width="1.5"/>'
            '<path d="M-36,30 Q-24,24 -12,30 Q0,36 12,30 Q24,24 36,30" fill="none" stroke="#1f4e79" '
            'stroke-width="2"/>')


def mauer():
    return ('<path d="M-30,30 L-30,-10 L-22,-10 L-22,-18 L-14,-18 L-14,-10 L-6,-10 L-6,-30 L6,-30 L6,-10 L14,-10 '
            'L14,-18 L22,-18 L22,-10 L30,-10 L30,30 Z" fill="#c2a878" stroke="#6b5530" stroke-width="2"/>'
            '<path d="M-6,30 L-6,14 Q0,6 6,14 L6,30 Z" fill="#4a3520"/>')


def woelfin():
    return ('<path d="M-30,6 Q-28,-8 -10,-8 L14,-8 L22,-20 L26,-12 L32,-10 L30,-2 L22,0 L18,8 L18,26 L12,26 '
            'L12,10 L-14,10 L-16,26 L-22,26 L-22,10 Q-30,10 -34,0 Z" fill="#6a6a6a" stroke="#333" '
            'stroke-width="1.5"/><circle cx="26" cy="-12" r="1.8" fill="#f2c230"/>')


SYMBOLE.update({
    "eule": eule, "helm": helm, "leier": leier, "bogen": bogen, "fluegelhut": fluegelhut, "hammer": hammer,
    "muschel": muschel, "traube": traube, "mensch": mensch, "schiff": schiff, "mauer": mauer,
    "woelfin": woelfin,
})


def kleine_figur(x, y, name, symbol, farbe):
    """Kleinere Figur für schon bekannte Verwandte (Radius 28, Name in Schrift 24)."""
    return (f'<g><circle cx="{x}" cy="{y}" r="28" fill="#ffffff" stroke="{farbe}" stroke-width="3"/>'
            f'<g transform="translate({x} {y}) scale(0.68)">{SYMBOLE[symbol]()}</g>'
            f'<text x="{x}" y="{y + 54}" text-anchor="middle" font-size="24" fill="{farbe}">{name}</text></g>')


def legende_unten(hoehe, zeilen):
    teile = []
    for i, (text, farbe) in enumerate(reversed(zeilen)):
        teile.append(f'<text x="16" y="{hoehe - 20 - 34 * i}" font-size="26" fill="{farbe}">{text}</text>')
    return "".join(teile)


def stufe_2():
    """Seite 1.2: die sechs Geschwister klein und grau, darunter die acht Kinder des Jupiter."""
    teile = []
    geschwister = (("Vesta", "flamme"), ("Ceres", "aehre"), ("Juno", "pfauenfeder"), ("Pluto", "kerberos"),
                   ("Neptun", "dreizack"), ("Jupiter", "blitz"))
    xs = (53, 160, 267, 373, 480, 587)
    teile.append(linie(587, 120, 587, 160))
    teile.append(linie(24, 160, 587, 160))
    kinder = (("Minerva", "eule"), ("Mars", "helm"), ("Vulcanus", "hammer"), ("Apollo", "leier"),
              ("Diana", "bogen"), ("Merkur", "fluegelhut"), ("Venus", "muschel"), ("Bacchus", "traube"))
    reihen_y = (240, 430, 620)
    spalten = (107, 320, 533)
    teile.append(linie(24, 160, 24, 550))
    for i, y in enumerate(reihen_y):
        bar = y - 70
        if i > 0:
            teile.append(linie(24, bar, 533 if i < 2 else 320, bar))
        anzahl = 3 if i < 2 else 2
        for x in spalten[:anzahl]:
            teile.append(linie(x, bar, x, y - R))
    for (x, (name, symbol)) in zip(xs, geschwister):
        teile.append(kleine_figur(x, 50, name, symbol, ALT))
    for k, (name, symbol) in enumerate(kinder):
        teile.append(figur(spalten[k % 3], reihen_y[k // 3], name, symbol, NEU))
    hoehe = 830
    teile.append(legende_unten(hoehe, [("Linien: Eltern und Kinder", "#333"),
                                       ("grau: schon bekannt", ALT), ("dunkelrot: neu auf dieser Seite", NEU)]))
    return hoehe, "".join(teile), (
        "Stammbaum: oben klein die sechs Geschwister, darunter die acht Kinder des Jupiter: Minerva, Mars, Vulcanus, "
        "Apollo, Diana, Merkur, Venus und Bacchus, jedes mit seinem Attribut")


def stufe_3():
    """Seite 1.5: Venus und Anchises, ihr Sohn Aeneas, dessen Sohn Julus, dann die Könige von Alba Longa."""
    teile = [linie(200, 70, 440, 70), linie(320, 70, 320, 210), linie(320, 326, 320, 390)]
    teile.append(kleine_figur(200, 70, "Venus", "muschel", ALT))
    teile.append(figur(440, 70, "Anchises", "mensch", NEU))
    teile.append(figur(320, 250, "Aeneas", "schiff", NEU))
    teile.append(figur(320, 430, "Julus", "mauer", NEU))
    teile.append(f'<line x1="320" y1="510" x2="320" y2="560" stroke="{LINIE}" stroke-width="3" '
                 'stroke-dasharray="8 6"/>')
    teile.append('<text x="320" y="592" text-anchor="middle" font-size="26" fill="#333">viele Generationen:</text>')
    teile.append('<text x="320" y="624" text-anchor="middle" font-size="26" fill="#333">Könige von Alba Longa</text>')
    hoehe = 760
    teile.append(legende_unten(hoehe, [("gestrichelt: viele Generationen", "#333"),
                                       ("grau: schon bekannt", ALT), ("dunkelrot: neu auf dieser Seite", NEU)]))
    return hoehe, "".join(teile), (
        "Stammbaum: die Göttin Venus und der Trojaner Anchises, darunter ihr Sohn Aeneas mit einem Schiff, darunter "
        "sein Sohn Julus mit einer Stadtmauer, dann gestrichelt viele Generationen von Königen von Alba Longa")


def stufe_4():
    """Seite 1.6: die Linie von Venus bis Julus grau, dann Rhea Silvia und Mars mit Romulus und Remus."""
    teile = [linie(200, 50, 440, 50), linie(320, 50, 320, 150), linie(320, 242, 320, 280)]
    teile.append(kleine_figur(200, 50, "Venus", "muschel", ALT))
    teile.append(kleine_figur(440, 50, "Anchises", "mensch", ALT))
    teile.append(kleine_figur(320, 180, "Aeneas", "schiff", ALT))
    teile.append(kleine_figur(320, 310, "Julus", "mauer", ALT))
    teile.append(f'<line x1="320" y1="372" x2="320" y2="410" stroke="{LINIE}" stroke-width="3" '
                 'stroke-dasharray="8 6"/>')
    teile.append('<text x="320" y="440" text-anchor="middle" font-size="24" fill="#333">Könige von Alba Longa</text>')
    teile.append(f'<line x1="320" y1="452" x2="320" y2="490" stroke="{LINIE}" stroke-width="3" '
                 'stroke-dasharray="8 6"/>')
    teile.append(linie(320, 490, 200, 490))
    teile.append(linie(200, 490, 200, 520))
    teile.append(linie(200, 560, 440, 560))
    teile.append(linie(320, 560, 320, 680))
    teile.append(linie(200, 680, 440, 680))
    teile.append(linie(200, 680, 200, 710))
    teile.append(linie(440, 680, 440, 710))
    teile.append(figur(200, 560, "Rhea Silvia", "flamme", NEU))
    teile.append(kleine_figur(440, 560, "Mars", "helm", ALT))
    teile.append(figur(200, 750, "Romulus", "woelfin", NEU))
    teile.append(figur(440, 750, "Remus", "woelfin", NEU))
    hoehe = 960
    teile.append(legende_unten(hoehe, [("gestrichelt: viele Generationen", "#333"),
                                       ("grau: schon bekannt", ALT), ("dunkelrot: neu auf dieser Seite", NEU)]))
    return hoehe, "".join(teile), (
        "Stammbaum: oben grau Venus und Anchises, Aeneas und Julus, gestrichelt die Könige von Alba Longa. Darunter "
        "Rhea Silvia mit einer Flamme und der Gott Mars, ihre Zwillinge Romulus und Remus mit einer Wölfin")


def helden():
    """Seite 1.3: wer im Trojanischen Krieg auf welcher Seite stand."""
    teile = ['<rect x="12" y="12" width="300" height="350" rx="12" fill="#eef3f8" stroke="#1f4e79" stroke-width="3"/>',
             '<rect x="328" y="12" width="300" height="350" rx="12" fill="#f8eeee" stroke="#8b1e1e" stroke-width="3"/>',
             '<text x="162" y="56" text-anchor="middle" font-size="30" font-weight="bold" fill="#1f4e79">Griechen</text>',
             '<text x="478" y="56" text-anchor="middle" font-size="30" font-weight="bold" fill="#8b1e1e">Trojaner</text>']
    for i, name in enumerate(("Menelaos", "Agamemnon", "Achill", "Odysseus")):
        teile.append(f'<text x="162" y="{120 + 64 * i}" text-anchor="middle" font-size="28" fill="#1f2f3f">{name}</text>')
    for i, name in enumerate(("Priamos", "Hektor", "Paris", "Aeneas")):
        teile.append(f'<text x="478" y="{120 + 64 * i}" text-anchor="middle" font-size="28" fill="#3f1f1f">{name}</text>')
    teile.append('<text x="320" y="420" text-anchor="middle" font-size="28" fill="#333">Helena: von Sparta nach Troja</text>')
    teile.append('<path d="M120,448 L520,448" stroke="#333" stroke-width="3"/><polygon points="530,448 516,440 516,456" fill="#333"/>')
    return 480, "".join(teile), (
        "Zwei Kästen. Griechen: Menelaos, Agamemnon, Achill, Odysseus. Trojaner: Priamos, Hektor, Paris, Aeneas. "
        "Darunter ein Pfeil: Helena kam von Sparta nach Troja")


DATEIEN = {
    "stammbaum-1": stufe_1, "stammbaum-2": stufe_2, "stammbaum-3": stufe_3, "stammbaum-4": stufe_4,
    "helden": helden,
}


def svg(hoehe, inhalt, titel):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 {hoehe}" width="640" height="{hoehe}" '
            f'font-family="Georgia, \'Times New Roman\', serif" role="img">'
            f'<title>{titel}</title>'
            f'<rect width="640" height="{hoehe}" fill="{HINTERGRUND}"/>{inhalt}</svg>\n')


def main():
    ziel = Path(__file__).resolve().parents[2] / "src" / "images"
    ziel.mkdir(parents=True, exist_ok=True)
    for name, stufe in DATEIEN.items():
        hoehe, inhalt, titel = stufe()
        (ziel / f"{name}.svg").write_text(svg(hoehe, inhalt, titel), encoding="utf-8")
        print(f"src/images/{name}.svg")


if __name__ == "__main__":
    main()
