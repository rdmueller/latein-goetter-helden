---
name: app-content
description: Use for any content work in this app - researching, writing, extending, correcting or reviewing its competencies, chapters, pages, rounds, questions, exercises, figures, terms or sources. This app's own content decisions; they take precedence over the generic lernapps content skills. Load it before you change any content.
---

# Content guide of this app

Explainer „Götter und Helden“ (App-ID `latein-goetter-helden` = Paketname in `package.json`, Speicherpräfix
`lernapps:latein-goetter-helden:`) für Latein als 2. Fremdsprache (Gymnasium, 1. und 2. Lernjahr), Strang-App
`latein/antike-kultur`. Bauauftrag lernapps/apps#541.

## Curriculum

- Lernlandkarte `latein` (https://lernapps.net/apps/map/latein.json), Strang `antike-kultur`. Die Karte stützt sich
  auf HE (Lehrplan G9 Latein L2, KC 2011), BY (LehrplanPLUS Latein 6–10) und NW (KLP Latein Sek I G9 2019); die
  Fundstellen stehen als Kommentare an jedem Baustein in `map/latein.yaml` von lernapps/apps.
- Richtstufe 5-6 = 1. und 2. Lernjahr (BY Klasse 6–7, HE/NW Klasse 7–8); 7-8 = 3. Lernjahr.
- Kein Material des Creators; Inhalt aus Karte, antiken Texten (nur Inhalt) und Wikipedia.

## Competencies

Kapitel 1 `kapitel-1` „Vom Olymp nach Troja und Rom“ (Stufe 5-6):

| Seite (Datei) | Baustein | Ich kann … |
|---|---|---|
| `kapitel-1/goetterfamilie.yaml` | `roemische-goetter` | die wichtigsten griechischen und römischen Götter mit ihren Aufgaben und Kennzeichen nennen (Teil 1: Saturn und seine Kinder) |
| `kapitel-1/goetter-griechisch-roemisch.yaml` | `roemische-goetter` | dito (Teil 2: Kinder des Jupiter, Unterschiede der Kulte) |
| `kapitel-1/troja.yaml` | `trojanischer-krieg` | die Sage vom Trojanischen Krieg … wiedergeben (Teil 1: Krieg) |
| `kapitel-1/odysseus.yaml` | `trojanischer-krieg` | dito (Teil 2: Irrfahrten des Odysseus) |
| `kapitel-1/aeneas.yaml` | `gruendungsmythos` | die Sage von Aeneas … erzählen (Teil 1: Aenēās) |
| `kapitel-1/romulus-und-remus.yaml` | `gruendungsmythos` | dito (Teil 2: Rōmulus und Remus, Selbstbild der Römer) |

Kapitel 2 `kapitel-2` „Sagen, Kult und Bilder“ (7-8, späteres Inkrement): `griechische-sagen`, `religion-und-kult`,
`rezeption-in-kunst-und-film`. Keine Wiederholungsseite: alle `requires` liegen in der App.

Übungen je Seite (ids):

- `goetterfamilie`: `einstieg-gewitter`, `eigene-goetter`, `attribut-bereich`, `ernte-bitten`, `roemische-namen`, `sage-ordnen`
- `goetter-griechisch-roemisch`: `einstieg-planeten`, `mars-wichtig`, `wer-hilft-wem`, `griechisch-latein`, `warum-mars`
- `troja`: `einstieg-streit`, `krieg-bewiesen`, `namen-latein`, `warum-pferd`, `troja-ordnen`
- `odysseus`: `einstieg-heimreise`, `odysseus-trojaner`, `station-gefahr`, `warum-niemand`, `odyssee-ordnen`
- `aeneas`: `einstieg-weg`, `aeneas-rom`, `helfer-und-gegner`, `warum-weiter`, `woerter-aeneas`
- `romulus-und-remus`: `einstieg-jahre` (number), `rom-ordnen`, `datum-bewiesen`, `wer-war-wer`, `warum-goetter`; danach Section `rueckblick`

Exercise ids: kurz, sprechend, pro Seite eindeutig.

## Content structure

Jede Seite, in dieser Reihenfolge (Section-ids fest, Titel passend zur Seite):

1. `einstieg` – ein Satz „Auf dieser Seite …“ + Station der Reise, dann eine Einstiegsaufgabe (meist
   `single-choice`), die man mit Alltagswissen lösen kann; Rückmeldung mit Grund.
2. `erklaerung` – Bild (Stammbaum-Stufe der Seite, ab 1.3 auch Sagen-Karte), Erzählung in kurzen Absätzen (höchstens
   4 Textblöcke am Stück), Tabelle griechisch | römisch (2 Spalten), ggf. `note` „Merke“.
3. `woerter` – `vocabulary` „Wörter für die Übungen“ (`languages: { source: de, target: la }`): jeder lateinische
   Name, der in einer Übung vorkommt, mit Makrons, `gender`, Genitiv in `forms`, Aussprache in `note`.
4. `uebung` – mindestens 4 Übungen von leicht nach schwer, Mischung wechselt; höchstens die Hälfte ratbare Typen.
5. `ausblick` – ein Satz zur nächsten Station (letzte Seite: Rückblick auf das Kapitel).

Länge: höchstens 350 Wörter Lesetext und 350 Wörter in Aufgaben je Seite.

Geschichte: keine erfundenen Personen. Die Reise selbst trägt die Seiten: Olymp → Troja → Irrfahrten → Karthāgō →
Latium → Rom. Jede Seite endet an der nächsten Station.

## Terminology

- Anrede: du. Kurze Sätze für Klasse 6/7.
- **Römische Namen im deutschen Text, in Tabellen, Optionen, Zuordnungen und Bildern in deutscher Form:** Saturn,
  Ops, Jupiter, Juno, Neptun, Pluto, Ceres, Vesta, Minerva, Mars, Apollo, Diana, Merkur, Vulcanus, Venus, Bacchus
  (auch Liber, nur nennen), Janus, Aeneas, Anchises, Julus, Romulus, Remus. Grund: „Iuppiter“ wird in der Sans-Schrift
  als „luppiter“ gelesen (Lernenden-Check #540).
- **Lateinische Form mit Makrons nur, wo ausdrücklich Latein gezeigt wird:** im `vocabulary`-Block und in Aufgaben,
  die den lateinischen Namen abfragen: Iuppiter, Iūnō, Neptūnus, Plūtō, Cerēs, Vesta, Sāturnus, Ops, Mārs, Apollō,
  Diāna, Mercurius, Vulcānus, Venus, Bacchus, Iānus, Aenēās, Anchīsēs, Iūlus, Rōmulus, Remus. Bei I- am Anfang
  (Iuppiter, Iūnō, Iūlus) dort einmal sagen, dass das I wie J klingt. Schreibaufgaben akzeptieren auch die deutsche
  Form (`accepted`).
- **Griechische Namen** in deutscher Schreibung ohne Makrons: Zeus, Hera, Poseidon, Hades, Demeter, Hestia, Kronos,
  Rhea, Athene, Ares, Apollon, Artemis, Hermes, Hephaistos, Aphrodite, Dionysos, Achill, Hektor, Odysseus, Helena,
  Paris.
- „Troja“ im deutschen Text; lateinisch nur wenn nötig *Trōia*. Numitor kommt nicht vor.
- Paar-Übungen: Apollō/Apollon als „Name bleibt gleich“ kennzeichnen (eindeutig, Regel 8).
- Plūtō: römischer Name für Hades; nicht mit dem Zwergplaneten verwechseln.
- Sage/Mythos = Erzählung, nicht Geschichte: Troja, Aenēās, Rōmulus und Remus immer als Sage kennzeichnen;
  753 v. Chr. = „nach römischer Überlieferung“.
- Götter paarweise nennen, aber nie „Mārs ist Ares“: „Die Römer setzten Mārs mit Ares gleich“.
- Begriffe: Attribut (Kennzeichen, das eine Figur auf Bildern trägt), Sage, Mythos, Stammbaum, Olymp, Unterwelt.
- Aussprache restituiert: c = k (Cerēs „Kéres“), v = w (Vesta „Westa“), ae = „ai“, i vor Vokal = j (Iūnō „Juno“).
- Übungsfelder (Frage, Option, info, explanation, Paare, cue) ohne Markdown, keine Sternchen.
- „Gottheit“, wenn Götter und Göttinnen gemeint sind. „Längenstriche“ statt „Makrons“ in Aufgabentexten.
- Nie „X ist der griechische Y“, sondern „Y heißt bei den Römern X“.

## Exercise patterns

| Muster | Form | Beispiel |
|---|---|---|
| Einstieg aus dem Alltag | `single-choice` vor der Erklärung, Antwort aus Alltagswissen ableitbar | `goetterfamilie.yaml` `einstieg-gewitter` |
| Attribut → Bereich | `matching` Attribut ↔ Bereich (verbindet Bild und Tabelle), rechte Seite ≤ 35 Zeichen | `goetterfamilie.yaml` `attribut-bereich` |
| Situation → Gott | `single-choice`: ein Mensch bittet um etwas; falsche Optionen sind echte Verwechslungen | `goetterfamilie.yaml` `ernte-bitten` |
| Römischen Namen schreiben | `language-task` `to-target`, `languages: { source: de, target: la }`, `form: { accents: ok, case: ok }`, Aufgabentext „Makrons musst du nicht schreiben.“ | `goetterfamilie.yaml` `roemische-namen` |
| Sage ordnen | `ordering` der Stationen (4–6 Einträge) | `goetterfamilie.yaml` `sage-ordnen` |
| Stimmt das? | `true-false` mit `hint` (sonst kein Grund bei falscher Antwort) und Grund in `explanation`; v. a. Mythos vs. Geschichte, Gleichsetzung | `goetterfamilie.yaml` `eigene-goetter` |
| Welche Erklärung stimmt? | `single-choice` mit plausiblen falschen Erklärungen | `troja.yaml` `warum-pferd` |
| Wer tat was? | `matching` Person ↔ Tat (rechts ≤ 35 Zeichen) | `aeneas.yaml` `helfer-und-gegner` |
| Lateinische Wörter | `language-task` Deutsch → Latein für Grundwörter (pater, fīlius, rēgīna, nāvis, equus) | `aeneas.yaml` `woerter-aeneas` |
| Jahre rechnen | `number` mit `tolerance`, `mistakes` und `hint` (kein Jahr 0) | `romulus-und-remus.yaml` `einstieg-jahre` |

- Übungswörter sind andere als die Beispiele der Erklärung, wo es geht.
- Jedes Wort einer Auswahl- oder Lückenaufgabe steht vorher auf der Seite (`woerter`).
- Kein Bild zeigt die Lösung einer Übung derselben Seite: Übungen fragen nie ab, was im Stammbaum direkt neben dem
  Namen steht (Attribut), sondern Bereiche, Situationen, griechische Namen oder die Reihenfolge der Sage.
- Zuordnung und Reihenfolge melden nur „n von m richtig“ (Laufzeit): die `explanation` muss die ganze Lösung erklären.
- Die Laufzeit mischt Optionen nicht: die richtige Option wechselt die Position.
- Schreibaufgaben: zu jedem Item `mistakes` für die typischen Verwechslungen und für den griechischen Namen.
- Eine Übung darf nicht vom Bild widerlegt werden (ein Bild, das alle Figuren gleich zeigt, legt nahe, dass alle gleich wohnen).
- Keine Datendatei, keine Komponente in Kapitel 1.

## Figures

- **Stammbaum** `src/images/stammbaum-<n>.svg`, erzeugt von `.vibe/tools/stammbaum.py` (Stufe n = Seite n). Breite
  640, Schrift ≥ 24, eigener heller Hintergrund. Jede Figur: Kreis mit Attribut-Symbol, darunter der deutsche Name (Jupiter, nicht Iuppiter). Geschwister nach dem Alter (links oben die älteste). Die Attribute nennt ein Textblock direkt nach dem Bild.
  Neue Figuren der Seite farbig (Rand und Name dunkelrot, #8b1e1e), ältere grau (#555). Legende unten links, unten
  rechts frei (Lizenz-Badge). `source: eigene Zeichnung`, `licence: CC0-1.0`.
  - Stufe 1 (1.1): Saturn (Sichel) und Ops (Stein in Tüchern); Kinder Vesta (Flamme), Ceres (Ähre), Juno
    (Pfauenfeder), Pluto (Kerberos), Neptun (Dreizack), Jupiter (Blitz); alle dunkelrot, weil neu.
  - Stufe 2 (1.2): + Kinder des Jupiter. Später: Helden-Zeile (1.3/1.4), Venus → Aeneas → Julus (1.5), Rhea Silvia
    + Mars → Romulus und Remus (1.6). Kapitel 2: Helden der griechischen Sagen.
- **Helden-Tafel** `src/images/helden.svg` (1.3): Griechen | Trojaner, Helena von Sparta nach Troja; aus
  `.vibe/tools/stammbaum.py`. Darum fragt 1.3 nicht ab, wer auf welcher Seite kämpfte (erst 1.4).
- **Sagen-Karte** `src/images/karte-<n>.svg` aus `.vibe/tools/karte.py`, schematisch, Hinweis „Sagen-Karte, nicht
  maßstäblich“; Wege ohne Nummern und Stationsnamen. Stufe 1 (1.3) Olymp, Sparta, Troja, Fahrt der Griechen;
  2 (1.4) + Ithaka, Odysseus blau gestrichelt; 3 (1.5) + Kreta, Karthago, Latium, Aeneas rot (noch kein Rom!);
  4 (1.6) + Rom. Weil die Karte den Weg des Aeneas zeigt, fragt 1.5 die Reiseroute nicht ab.
- **Gemälde** (gemeinfrei, Wikimedia Commons, PD-Art, auf 720 px verkleinert): `barocci-aeneas.jpg` (Federico
  Barocci, Aeneas’ Flucht aus Troja, 1598, Galleria Borghese) auf 1.5; `rubens-romulus-remus.jpg` (Peter Paul
  Rubens, Romulus und Remus, um 1615, Kapitolinische Museen) auf 1.6. `source` = Commons-Seite, `licence:
  gemeinfrei`. Übungen fragen nicht ab, was die Gemälde zeigen (Aeneas trägt den Vater; die Wölfin).
  Stammbaum-Stufe 3 (1.5): Venus und Anchises → Aeneas → Julus → Könige von Alba Longa; Stufe 4 (1.6): dazu Rhea
  Silvia und Mars → Romulus und Remus.
- `alt` sagt, was das Bild zeigt; `caption`, worauf man achten soll.

## Sources

- Lernlandkarte `latein` (Strang antike-kultur).
- Wiktionary (en) für die Längen der lateinischen Namen; bei Abweichung Lewis & Short (Trōia).
- Antike Texte nur inhaltlich: Hesiod, Theogonie (Kronos verschlingt seine Kinder); Homer, Ilias 15 (Losteilung der
  Welt), Ilias und Odyssee; Vergil, Aeneis; Livius, Ab urbe condita I 1–7.
- Wikipedia (de): Olympische Götter, Kronos, Saturn (Mythologie), Vesta (Mythologie), Ceres, Trojanischer Krieg,
  Troja, Odyssee, Aeneas, Romulus und Remus.
- Fakten übernommen, keine Sätze.

## Adding a chapter or round

1. Neuen Ordner `src/kapitel-2/` mit `chapter.yaml`; Kapitel in `chapters` von `src/app.yaml` eintragen.
2. Pro Baustein eine oder zwei Seiten, `competencies: [<id>]` mit der Karten-id, Reihenfolge nach `requires`.
3. Seitenaufbau wie unter „Content structure“; Muster aus „Exercise patterns“; Filme nur beschreiben, keine
   Filmbilder.
4. Stammbaum: in `.vibe/tools/stammbaum.py` eine neue Stufe anlegen, SVG erzeugen; Karte entsprechend.
5. 1 bis 3 ihrer Übungen in `selfAssessment` der `chapter.yaml` aufnehmen, wie Skill `lernapps-explainer-self-assessment` sagt
   (Kapitel 1: je Seite 2 Übungen, die man nicht raten kann, in 3 Schritten zu je 4).
6. `npx vp build`, `npx vp check --fix`, `npx --no -- lernapps check`; Lernenden-Check und fachliche Prüfung; Commit.

## Rules learned from mistakes

- Aus #528 übernommen: kein Markdown in Übungsfeldern; rechte Seiten bei `matching` ≤ 35 Zeichen; ist eine falsche
  Option „auch richtig“, sagt das `info` es sofort; Tabellen bei 360 px höchstens 2 Spalten; jedes Übungswort steht
  vorher auf der Seite; kein Bild zeigt die Lösung; nur eindeutige Beispiele; jedes lateinische Wort hat in der App
  eine Bedeutung; SVG-Schrift ≥ 24 bei 640 px, Legende unten links.
- Aus #540 und der Musterseite: deutsche Namensformen im Text; richtige Option nicht immer an derselben Stelle;
  Aussprachehinweise nicht in `note` des Vokabelblocks (verrät beim Abdecken das Wort), sondern als Text davor;
  `true-false` braucht `hint`; Seitentext höchstens 350 Wörter in Aufgaben (Erklärungen kurz halten).
