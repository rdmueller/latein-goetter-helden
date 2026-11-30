---
# Read by the hooks, the review, the evals. Schema: @lernapps/tooling/guidance/plan-front-matter.v1.schema.json
# Written by `lernapps plan` and the hooks. Never change a key or a value by hand.
# Archetype, null until chosen in Explore. Allowed values: explainer, interactive, quiz.
archetype: explainer
# Current phase. Allowed values: explore, plan, code, commit.
phase: commit
# prePushFailures: failed pre-push runs, written by the hook.
prePushFailures: 0
# failedChecks: failed rules and runs, written by lernapps check and the hooks.
failedChecks: {}
---

# Plan: Götter und Helden (Latein), erste Version

<!--
For you, the assistant. The process is in AGENTS.md; this plan holds the method.
- `npx --no -- lernapps plan next` prints the task to do now, `plan done` ticks it and prints the next one.
- You write only below Goal, Key decisions, Notes, Answers, Entry draft, Content method and Retrospective, in the
  creator's language. Delete the comment of a section once the section is filled.
- Work on the branch `work`, locally: push nothing before Commit.
-->

*Begonnen am 30.11.2026. Explore, Plan, Code, Commit.*

## Goal

Lernende im 1. und 2. Lateinjahr lernen die wichtigsten griechischen und römischen Götter mit ihren Attributen kennen und folgen den Sagen vom Olymp über Troja bis zur Gründung Roms. Ein Stammbaum der Götter und Helden und eine Reisekarte wachsen von Seite zu Seite mit.

## Key decisions

- Archetyp **explainer**: Die Sagen müssen erst erzählt und mit Bildern erklärt werden, bevor geübt wird; Bauauftrag #541 nennt „Explainer“.
- Strang-App `latein/antike-kultur`; erste Version = Kapitel 1 (Stufe 5-6), Kapitel 2 (7-8) kommt später als `increment/7-8`.
- Kapitel 1 bekommt **6 Seiten statt 3** (je Baustein zwei Seiten), weil jeder Baustein zu groß für 350 Wörter ist (guess). `explainer-design`: „A large one may take several pages“.
- Keine Wiederholungsseite: `roemische-goetter` hat kein `requires`; die beiden anderen bauen nur auf Seiten dieser App auf (aus der Karte).
- Durchgehendes Bild: ein **Stammbaum** (SVG, Seite für Seite um Figuren mit Attribut erweitert) und eine **Reisekarte** Olymp → Troja → Irrfahrten → Karthāgō → Latium → Rom (guess). Kapitel 2 hängt Helden der griechischen Sagen an den Stammbaum und Tempel/Kult an die Karte.
- Keine erfundenen Kinder; die „Geschichte“ ist die Reise selbst: jede Seite endet an der nächsten Station (guess).
- Nur Deutsch (guess). Römische Namen lateinisch mit Makrons, griechische Namen in deutscher Schreibung ohne Makrons (Creator).
- Bilder: vor allem selbst gezeichnete SVGs; dazu höchstens 2 gemeinfreie Gemälde von Wikimedia Commons (PD-Art), Nachweis im Bild (guess). Keine Fotos von 3D-Objekten mit unklarer Lizenz.
- Kein `scope`: keine `open-task`, kein Material des Creators (structure.md).
- Übungen: nur von der App geprüfte Aufgaben; Schreibaufgaben mit `accents: ok`, der Aufgabentext sagt, dass Makrons nicht nötig sind.

## Notes

### Strang und Bausteine (aus `map/latein.yaml`, unverändert)

Strang `latein/antike-kultur` („Antike Kultur und ihr Fortwirken“). Alle sechs Bausteine sind Lücken (keine App übt sie).

| Kapitel | Seite | Baustein | Ich kann … (Karte) | requires |
|---|---|---|---|---|
| 1 Vom Olymp nach Troja und Rom (5-6) | 1.1, 1.2 | `roemische-goetter` | die wichtigsten griechischen und römischen Götter mit ihren Aufgaben und Kennzeichen nennen | – |
| | 1.3, 1.4 | `trojanischer-krieg` | die Sage vom Trojanischen Krieg und den Irrfahrten des Odysseus in ihren wichtigsten Stationen wiedergeben | roemische-goetter |
| | 1.5, 1.6 | `gruendungsmythos` | die Sage von Aeneas sowie von Romulus und Remus erzählen und erklären, was sie für das Selbstbild der Römer bedeutet | trojanischer-krieg |
| 2 Sagen, Kult und Bilder (7-8, später) | – | `griechische-sagen`, `religion-und-kult`, `rezeption-in-kunst-und-film` | | roemische-goetter / griechische-sagen |

Richtstufe: Latein als 2. Fremdsprache, Lernjahr 1–2 → Teil 1 → 5-6 (Kartenkopf). Wiederholung: keine nötig.

### Seiten von Kapitel 1

1. `kapitel-1/goetterfamilie` – Die Götterfamilie auf dem Olymp: Sāturnus/Kronos und seine Kinder Iuppiter/Zeus, Iūnō/Hēra, Neptūnus/Poseidōn, Plūtō/Hadēs, Cerēs/Dēmētēr, Vesta/Hestia; Attribute (Blitz und Adler, Pfau, Dreizack, Unterwelt/Kerberos, Ähren, Herdfeuer).
2. `kapitel-1/goetter-griechisch-roemisch` – Die nächste Generation und was Rom anders macht: Minerva/Athēnē (Eule, Helm), Mārs/Arēs (Speer, Helm), Apollō/Apollōn (Leier, Bogen), Diāna/Artemis (Bogen, Hirschkuh), Mercurius/Hermēs (Flügelhelm, Heroldstab), Vulcānus/Hēphaistos (Hammer, Amboss), Venus/Aphroditē (Taube, Muschel), Bacchus/Dionȳsos (Weinrebe). Unterschiede: Mārs ist in Rom Vater des Rōmulus und hoch geehrt, Arēs in Griechenland wenig beliebt; Iānus hat kein griechisches Gegenstück; Vesta hat in Rom einen eigenen Staatskult. Iuppiter/Zeus heißen gleich „Himmelsvater“, aber die Götter sind nicht einfach dieselben.
3. `kapitel-1/troja` – Der Trojanische Krieg (Sage): Apfel der Eris, Urteil des Paris, Helena, zehn Jahre Krieg, Achillēs und Hector, das hölzerne Pferd, Fall Trojas. Hinweis: Die Stadt Troja hat es gegeben (Ausgrabungen bei Hisarlık); ob der Krieg so stattfand, weiß niemand.
4. `kapitel-1/odysseus` – Die Irrfahrten des Odysseus/Ulixēs: Kyklop Polyphem, Aiolos, Kirke, Sirenen, Skylla und Charybdis, Heimkehr nach Ithaka nach zehn Jahren. Stationen in Reihenfolge.
5. `kapitel-1/aeneas` – Aenēās: Flucht aus Troja mit Vater Anchīsēs und Sohn Ascanius/Iūlus, Dīdō in Karthāgō, Ankunft in Latium, Lāvīnia; Iūlus gründet Alba Longa. Aenēās als Brücke vom griechischen Mythos nach Rom; Venus ist seine Mutter.
6. `kapitel-1/romulus-und-remus` – Rōmulus und Remus: Rhea Silvia und Mārs, Amūlius setzt die Zwillinge am Tiberis aus, die Wölfin (lupa), Hirte Faustulus, Gründung auf dem Palātium, Streit der Brüder (altersgerecht: Livius nennt zwei Fassungen). 753 v. Chr. = römische Überlieferung (Varro), nicht belegtes Datum. Selbstbild: Abstammung von Göttern (Venus, Mārs) und von Troja; Iūlius Caesar und Augustus führten sich auf Iūlus zurück. Kapitelabschluss: Rückblick auf Stammbaum und Karte.

### Wie Lernende dorthin kommen, und welche Fehlvorstellung die Rückmeldung abfängt

- `roemische-goetter`: Sie erschließen Götter aus Attributen (Bild → Zuständigkeit → Name) statt Listen zu lernen. Fehlvorstellungen: „Griechische und römische Götter sind dasselbe“ (Mārs/Arēs, Iānus); Verwechslung Diāna/Minerva (beide jungfräulich), Neptūnus/Plūtō (Brüder); „Venus ist die Frau des Mārs“ (sie ist mit Vulcānus verheiratet).
- `trojanischer-krieg`: Sie ordnen Stationen und begründen Ursache und Folge (Apfel → Urteil → Raub → Krieg → Pferd). Fehlvorstellungen: „Der Trojanische Krieg ist sicher geschichtlich belegt“; „Odysseus ist ein Trojaner“; „Das Pferd war ein Geschenk der Trojaner“.
- `gruendungsmythos`: Sie verbinden beide Stränge auf der Karte und am Stammbaum (Venus → Aenēās → Iūlus … → Rhea Silvia + Mārs → Rōmulus). Fehlvorstellungen: „Aenēās hat Rom gegründet“; „753 v. Chr. ist bewiesen“; „Die Wölfin ist eine Göttin“.

### Umfang

- Drin: Götter (12 Olympier + Sāturnus, Plūtō, Iānus), Trojanischer Krieg, Odyssee in Stationen, Aenēās, Rōmulus und Remus, Selbstbild der Römer.
- Draußen: Ovids Metamorphosen als Text (#538), Monate und Feste (#543), Königszeit nach Rōmulus (#542), Kult und Opfer (Kapitel 2), Filme (Kapitel 2, nur beschrieben), alle weiteren griechischen Sagen (Kapitel 2).
- Datenumfang: genau die 12 Olympier (Hestia/Vesta statt Dionȳsos nach älterer Liste – beide werden gezeigt, mit Hinweis, dass die Listen schwanken) plus Sāturnus, Plūtō, Iānus.
- Sprache: Deutsch; Beispiele lateinisch mit Makrons, Aussprache restituiert (c = k, ae = „ai“, v = w) als kurzer Hinweis bei den Namen.
- Nur geprüfte Übungen; keine Stimme für Latein, Aussprache als Lesehilfe („Ai-nee-aas“).

### Quellen (geöffnet)

- Lernlandkarte `map/latein.yaml` (Strang antike-kultur, Kommentare mit HE/BY/NW-Fundstellen).
- Wiktionary (en) für Längen: Iuppiter, Iūnō, Minerva, Mārs, Venus, Mercurius, Apollō, Dīāna (Wiktionary: Dī̆āna, schwankend), Vesta, Vulcānus, Cerēs, Plūtō, Bacchus, Iānus, Sāturnus, Aenēās, Anchīsēs, Iūlus, Rōmulus, Remus, Amūlius, Faustulus, Tiberis, lupa, Palātium, Latium, Alba, Troia, Troiānus, Ulixēs, Achillēs, Priamus, Helena, Lāocoōn, Paris, Agamemnōn, Menelāus, Turnus, Dīdō, Carthāgō, Herculēs, Cupīdō.
- Noch zu prüfen im Code: Neptūnus, Ascanius, Lāvīnia, Latīnus, Hector, Sinōn, Rhēa Silvia, Italia, Penātēs.
- Antike Texte (gemeinfrei, nur Inhalt): Livius, Ab urbe condita I 1–7 (Aenēās, Zwillinge, zwei Fassungen vom Tod des Remus); Vergil, Aeneis; Homer, Ilias und Odyssee.
- Wikipedia (de): Olympische Götter, Trojanischer Krieg, Troja (Hisarlık), Odyssee, Aeneas, Romulus und Remus, Ab urbe condita (Varronische Zählung 753 v. Chr.).

### Prüfungen in Code

- Musterseite: Lernenden-Check und fachliche Prüfung, Befunde umgesetzt (siehe Checkpoint b).
- Seiten 1.2–1.6, fachliche Prüfung: 12 Olympier (Bacchus kam später dazu), Eris nicht eingeladen, Homer erzählt nur einen Teil, Polyphem nicht erste Station, Amulius gestürzt, Sīrēnēs, Vergil/Livius, Rechenweg 753 v. Chr., Julius-Caesar-Bezug, Mars-Romulus-Vorgriff erklärt.
- Ganze App, Lernenden-Check: Pfauenfeder einheitlich, „zwölf“ auf 1.1 entfernt, Kleinasien = heutige Türkei, Homer eingeführt, Odysseus und Aeneas auf 1.3 eingeführt, „Urteil des Paris“ eingeführt, Kreta im Text, Vestalinnen durften nicht heiraten, Tiber als Fluss, Großvater erklärt, letzte Karte mit allen Stationen und Tiber, Ithaka als Insel, Bildunterschriften der Stammbäume präzisiert, fehlende Gründe bei Schreibaufgaben ergänzt.
- Bleibt: Zuordnung/Reihenfolge melden nur „n von m“ (Laufzeit); Kerberos bei 360 px klein; Karte schematisch.

### Offen / Abweichungen

- Doppelte Aufgaben in Explore: Im Fallback habe ich die Explainer-Abschnitte von Hand an den archetype-Markern eingefügt; `lernapps skills --archetype explainer` hat sie danach noch einmal eingesetzt. Die Duplikate in Code sind per `plan skip` abgehakt; die zwei in Explore bleiben offen (plan hakt keine frühere Phase ab), inhaltlich erledigt. Tooling-Fund für den Creator.

- Wiktionary gibt **Numitōr** und **Troia** (ohne Makron); Lewis & Short haben Numitor, -ōris und Trōia. Vorschlag: Numitor nicht in Übungen; Troia wie Wiktionary (guess).
- `npx --yes @lernapps/tooling init` ist in dieser Session blockiert; Explore und Plan laufen nach der Fallback-Anleitung von llms.txt. Vor Code muss init laufen.

## Explore

<!--
- Find out what the app teaches, for whom, how much and how it looks. Ask; write no code, run no `create`.
- An answer counts only in the creator's words under "Answers". At most 2 questions per message, one topic each.
-->

### Tasks

- [x] Check the start: the folder `.agents/skills/lernapps-app` exists (else stop and tell the creator that the folder
      was not started with `init`), and `git branch --show-current` prints `work` (else `git switch -c work`).
- [x] Load skill `lernapps-app`. Tell the creator in two sentences what a lernapps app is and where it will live: at
      their own address, free and public, and once listed as a copy on lernapps.net. Say that the technical part
      (GitHub) comes at the end and that you do it.
- [x] Interview: ask the topics "Goal" and "Learners" of "Answers".
- [x] Load skill `lernapps-map-assignment` and read the learning map of the subject as it says. The creator brings
      the content themselves (material, a word list, the pages): note under "Notes" which competencies of the map it
      covers. Else write the skill's assignment, with its story; the creator's yes answers the topics Content and
      Amount. A subject without a map: skip this task and say so.
- [x] Load skill `lernapps-exercise-patterns` and read its reference for the subject. Note under "Notes" how learners
      will practise what the goal names.
- [x] Choose the archetype as skill `lernapps-app` says: read the README of each archetype in question, then tell the
      creator in plain words what the chosen one can and cannot do. Write the archetype and its reason under "Key
      decisions".
- [x] Run `npx --no -- lernapps skills --archetype <name>` with the chosen archetype. It installs the archetype's
      skills and adds the archetype's tasks to this plan.
- [ ] Load skill `lernapps-explainer-design`. An explainer has the look of the runtime: write "fixed by the
      archetype" under the topic "Look and feel" of "Answers".
- [x] Load skill `lernapps-explainer-design`. An explainer has the look of the runtime: write "fixed by the
      archetype" under the topic "Look and feel" of "Answers".
- [x] Interview: ask every other topic of "Answers", in order. Leave out only a topic that an answer of the creator
      already covers, and note which answer. A topic nobody answered is asked once before you write an assumption
      with "(guess)".
- [x] Load skill `lernapps-content-research` and research as it says. Write under "Notes": the strand or subject, the
      competencies by chapter with their ids, the sources you opened.
- [ ] Write under "Notes" which competency goes on which page and which pages form a chapter, as "Map the content" of
      skill `lernapps-explainer-design` says. Per page, name the prerequisites the app does not practise.
- [x] Write under "Notes" which competency goes on which page and which pages form a chapter, as "Map the content" of
      skill `lernapps-explainer-design` says. Per page, name the prerequisites the app does not practise.
- [x] Write under "Notes", one line per competency: how learners get there (they derive it, they do not only read it
      off), and which misconception the feedback catches.
- [x] Write under "Notes" the scope: what is in, what is out and why, the data range (for example "all main-group
      elements", never a silent "1–20"), the languages.
- [x] **Checkpoint:** research. Show in plain words: the strand or why none, the competencies by chapter, the didactic
      approach, the scope, every "(guess)", the sources and what is unchecked, the archetype and its reason. Stop and
      wait. Changes: change them, then ask again.
      Creator: Plan: freigegeben. 6 Seiten (2 je Baustein) passen, Odysseus gehört laut Karte (iCan von trojanischer-krieg) hinein. Die Reise als Geschichte ohne erfundene Kinder: ja. Barocci und Rubens sind gemeinfrei, mit Nachweis.

### Answers

<!-- The interview: per topic the creator's answer, in their words. Keep the topics. -->

- Goal: „Ich kenne die wichtigsten griechischen und römischen Götter und Mythen, weiß, wie die Römer ihre Götter verehrten, und erkenne Mythen in Kunst und Film wieder.“ (Bauauftrag #541)
- Learners: „Latein ist die 2. Fremdsprache am Gymnasium; … 5-6 = 1. und 2. Lernjahr.“ Stufen 5-6, 7-8.
- Model and focus: „Ein Stammbaum der Götter und Helden wächst mit; jede Figur trägt ihr Attribut (Blitz, Dreizack, Eule …). Die Mythen werden als Geschichten erzählt und mit Vasenbildern, Gemälden und Filmen verglichen. Aenēās verbindet den griechischen Mythos mit Rom.“
- Hurdles: „Griechische und römische Namen paarweise und richtig …, aber nicht gleichsetzen, wo die Kulte sich unterscheiden. Mythos ist Erzählung, keine Geschichte …“
- Content: aus Karte, Lehrplänen der Karte, Wikipedia und Wiktionary; ich schreibe ihn (Gemeinsame Regeln).
- Amount: „Erste Version = nur die Kapitel der niedrigsten Stufe“ – Kapitel 1 mit `roemische-goetter`, `trojanischer-krieg`, `gruendungsmythos`.
- Languages: nicht genannt → Deutsch (guess).
- Look and feel: fixed by the archetype.
- Terms: Götter, Helden, Sage/Mythos, Attribut, Stammbaum (aus dem Bauauftrag).
- Creator-Antwort Checkpoint Recherche und Plan: „Plan: freigegeben. 6 Seiten (2 je Baustein) passen, Odysseus gehört laut Karte (iCan von `trojanischer-krieg`) hinein. Die Reise als Geschichte ohne erfundene Kinder: ja. Barocci und Rubens sind gemeinfrei (Fotos gemeinfreier 2D-Werke auf Commons sind PD), mit Nachweis.“
- Schreibweisen (Creator): „Römische Namen lateinisch mit Makrons … Griechische Namen in der üblichen deutschen Schreibung ohne Makrons: Zeus, Hera, Athene, Poseidon, Hades, Hermes, Hephaistos, Aphrodite, Dionysos, Achill(eus), Hektor, Odysseus, Helena, Paris. Troja im deutschen Text als ‚Troja‘; lateinisch nur, wenn nötig, als Trōia. Numitor weglassen. Apollō/Apollon: in der Paar-Übung kennzeichnen, dass der Name gleich bleibt (Regel 8). Bei Bacchus kurz nennen, dass die Römer ihn auch Līber nannten, aber nicht abfragen. Plūtō: nicht mit dem Zwergplaneten verwechseln lassen.“
- Finding the app: nicht genannt → „Latein Götter“, „Trojanischer Krieg“, „Gründungssage Rom“, „Aeneas Romulus Remus“ (guess).

## Plan

<!--
- Map the confirmed content onto the archetype. No new content questions: a gap in the content goes back to Explore.
- The creator confirms the plan in one read. After the yes you work on your own.
-->

### Tasks

- [x] Map the content as "Map the content" of skill `lernapps-explainer-design` says, and write the result under
      "Content method".
- [x] Choose a pattern per competency as skill `lernapps-exercise-patterns` says, and add it to "Content method".
- [x] Add to "Content method" one line per page, as "Engagement" of skill `lernapps-explainer-design` says: the
      opening task, the change of activity, the reward, the story.
- [x] Add to "Content method" one line per page, as "Engagement" of skill `lernapps-explainer-design` says: the
      opening task, the change of activity, the reward, the story.
- [x] Add the tasks of Code, each one a piece of work that ends in a commit. First the pattern: one complete page or
      screen, `npx --no -- lernapps plan add --at pattern "<task>"`. Then the others, one call each:
      `npx --no -- lernapps plan add --at pages "<task>"`. Each task says what it builds and what it shows.
- [x] Draw a sketch of each screen, component or interactive exercise: a static SVG or image, or the steps with what
      learners see after each. Keep the files in `.vibe/sketches/`.
- [x] Show the creator, short: goal, competencies by chapter, the Code tasks, the sketches, and the content method in
      plain words (what learners see and do, what the app cannot do). At most 2 questions.
- [x] **Checkpoint:** confirm the plan and the content method. Stop and wait for an explicit yes. Changes: change
      them, then ask again.
      Creator: Plan: freigegeben. 6 Seiten (2 je Baustein) passen … Die Reise als Geschichte ohne erfundene Kinder: ja.

### Content method

**Muster (aus `lernapps-exercise-patterns`, Geschichte/Fremdsprachen):**

- *Attribut → Gott* (erkennen): `single-choice` mit einem neu gezeichneten Attribut-Bild ohne Namen; falsche Optionen sind echte Verwechslungen, jede mit Grund.
- *Paare griechisch–römisch* (zuordnen): `matching`, rechte Seite ≤ 35 Zeichen, Rückmeldung „n von m richtig“.
- *Zuständigkeit* (zuordnen): `matching` Gott ↔ Aufgabe (Meer, Krieg, Weisheit …).
- *Name schreiben* (anwenden): Texteingabe, `accents: ok`, Aufgabentext: „Makrons musst du nicht schreiben.“
- *Stationen ordnen* (ordnen): `ordering` für Troja, Odyssee und Gründungssage.
- *Stimmt das?* (beurteilen): `true-false` mit Grund, v. a. Mythos vs. Geschichte, Gleichsetzung der Götter.
- *Warum?* (erklären): `single-choice` „Welche Erklärung stimmt?“ mit plausiblen falschen Erklärungen (Selbstbild der Römer, warum Aenēās wichtig ist).
- Jede Seite: Einstiegsaufgabe vor der Erklärung, dann ≥ 4 Übungen von leicht nach schwer, Mischung wechselt; Block „Wörter für die Übungen“ (`vocabulary`) vor den Übungen.

**Bilder:**

- *Stammbaum* (SVG, selbst gezeichnet, 640 px breit, Schrift ≥ 24, Legende unten links): Knoten = Figur mit rundem Attribut-Symbol, darunter römischer Name, kleiner griechischer Name. Seite 1.1: Sāturnus + 6 Kinder; 1.2: + 8 Kinder des Iuppiter; 1.3/1.4: + Helden (Paris, Helena, Achillēs, Hector, Ulixēs) als eigene Zeile „Helden“; 1.5: Venus → Aenēās → Iūlus; 1.6: … → Rhea Silvia + Mārs → Rōmulus und Remus. Neue Knoten farbig hervorgehoben, alte grau. Lernhandlung: Lernende lesen, wer mit wem verwandt ist, und finden auf 1.5/1.6 den Weg von Venus und Mārs zu Rōmulus. Die Übungen der Seite fragen nie, was der Stammbaum direkt zeigt (Regel 7): Sie nutzen neue Attribut-Bilder, Beschreibungen von Vasenbildern oder Umkehrfragen.
- *Reisekarte* (SVG, selbst gezeichnet, schematisch, kein Maßstab, Hinweis „Sagen-Karte“): Olymp, Troja, Ithaka, Karthāgō, Latium, Alba Longa, Rom. Wächst ab 1.3; Pfeile für Odysseus und Aenēās in zwei Farben + Strichart (nicht nur Farbe). Lernhandlung: die Reise mitverfolgen; Übungen ordnen Stationen, ohne dass die Karte die Reihenfolge der gefragten Stationen nummeriert.
- *Attribut-Bilder* für Übungen: kleine SVGs (Blitz, Dreizack, Eule, Leier …) ohne Beschriftung.
- *Gemälde* (gemeinfrei, Wikimedia Commons, PD-Art, Nachweis mit Künstler, Jahr, Ort, Lizenz): Federico Barocci, „Aeneas’ Flucht aus Troja“ (1598) auf 1.5; Peter Paul Rubens, „Romulus und Remus“ (um 1615) auf 1.6 – nur wenn die Commons-Seite PD bestätigt; sonst SVG (guess).

**Daten:** keine `timeline` und kein `generated` in Kapitel 1 → keine Datendatei nötig (guess).

**Komponenten:** keine; jede Aufgabe geht mit eingebauten Blöcken (`prefer-built-in-block`).

**Seiten – Einstieg, Wechsel, Belohnung, Station:**

- 1.1 Götterfamilie – Einstieg: „Ein Blitz, ein Dreizack, ein Pfau: Wer könnte das wohl tragen?“ (raten, Grund in der Rückmeldung). Wechsel: Bild Stammbaum → kurze Erzählung (Sāturnus verschlingt seine Kinder, altersgerecht) → Übungen. Belohnung: die erste Zeile des Stammbaums ist „deine“. Station: Olymp; weiter zu den Kindern des Iuppiter.
- 1.2 Griechisch und römisch – Einstieg: „Ein Spiel heißt ‚Hermes‘, eine Firma ‚Nike‘ … Kennst du griechische Götternamen?“ Wechsel: Stammbaum Zeile 2 → Tabelle (2 Spalten: römisch | griechisch) → Kasten „Merke: nicht dasselbe“ (Mārs/Arēs, Iānus, Vesta) → Übungen. Belohnung: vollständiger Götterhimmel. Station: vom Olymp blicken die Götter auf Troja.
- 1.3 Troja – Einstieg: „Ein goldener Apfel ‚für die Schönste‘ – was kann da schiefgehen?“ Wechsel: Erzählung in 4 Bildern (SVG-Bildleiste) → Kasten „Sage oder Geschichte?“ → Übungen. Belohnung: Helden-Zeile im Stammbaum. Station: Troja fällt; zwei Männer reisen ab – Odysseus und Aenēās.
- 1.4 Odysseus – Einstieg: „Zehn Jahre für eine Heimreise – was könnte dazwischenkommen?“ Wechsel: Reisekarte mit Odysseus’ Weg → kurze Stationen → Übungen (Ordnen, Zuordnen Station ↔ Gefahr). Belohnung: Odysseus kommt heim. Station: der andere Reisende, Aenēās.
- 1.5 Aenēās – Einstieg: „Warum sollten Römer stolz auf einen Trojaner sein?“ (Vermutung). Wechsel: Gemälde Barocci → Karte mit Aenēās’ Weg → Stammbaum Venus → Aenēās → Iūlus → Übungen. Belohnung: Brücke Griechenland–Rom steht. Station: Latium; viele Generationen später …
- 1.6 Rōmulus und Remus – Einstieg: „Rom wurde 753 v. Chr. gegründet – woher wissen wir das eigentlich?“ Wechsel: Erzählung → Stammbaum fertig → Kasten „Merke: 753 ist Überlieferung“ → Übungen → Rückblick auf Kapitel 1 (Karte + Stammbaum ganz). Belohnung: „Du kannst die Geschichte Roms von den Göttern bis zur Gründung erzählen.“

**Kapitel 2 später:** neue Seiten unter `kapitel-2/`; der Stammbaum bekommt eine Zeile „Helden der griechischen Sagen“ (Herculēs, Thēseus, Daedalus, Īcarus …), die Karte Orte des Kults (Delphi, Tempel auf dem Kapitol). Filme nur beschrieben, keine Filmbilder.

**Code-Aufgaben (per `plan add`, sobald init läuft):** pattern: Seite 1.1 Götterfamilie mit Stammbaum-Stufe 1. pages: 1.2, 1.3, 1.4, 1.5, 1.6 (je eine Aufgabe), dann Selbsteinschätzung.
<!-- An explainer: per figure, model and component its learning action in two to four sentences
(`explainer-representation-explained`); per page its prerequisites the app does not practise, and which get a recap
page, which a link. -->
<!-- An explainer: per figure, model and component its learning action in two to four sentences
(`explainer-representation-explained`); per page its prerequisites the app does not practise, and which get a recap
page, which a link. -->

## Code

<!--
- Build the app, locally on `work`, on your own. After each task: `plan done`, then one commit with the work and this
  plan. The hooks check each commit; a failing check is fixed from its message, as skill `lernapps-cli` says.
- What you cannot decide: choose, write it under "Key decisions" with "(guess)", go on.
- The creator asks for a change: say your reading in one sentence first, then change every place it holds for
  (`feedback-applied-everywhere`).
-->

### Tasks

- [x] Load skill `lernapps-cli`. Create the app as its section "Create" says:
      `npx --no -- lernapps create --archetype explainer`.
- [x] Fill the content guide `.agents/skills/app-content/SKILL.md` from "Notes" and "Content method": every heading,
      no "FILL IN" left. Commit it before any content.
- [x] Load skill `lernapps-explainer`.
- [x] Load skill `lernapps-content-questions`. Read whole, with your file tool:
      `.agents/skills/lernapps-explainer/references/blocks.md` and
      `.agents/skills/lernapps-explainer/references/exercises.md`. A foreign language: also
      `references/language-tasks.md` in the same folder. A component in the plan: also `references/components.md`.
- [x] Decide whether the app needs `scope`, as "`scope`" in
      `.agents/skills/lernapps-explainer/references/structure.md` says. Write the choice under "Key decisions".
- [x] (skipped: doppelt eingetragen, schon erledigt) Load skill `lernapps-content-questions`. Read whole, with your file tool:
      `.agents/skills/lernapps-explainer/references/blocks.md` and
      `.agents/skills/lernapps-explainer/references/exercises.md`. A foreign language: also
      `references/language-tasks.md` in the same folder. A component in the plan: also `references/components.md`.
- [x] (skipped: doppelt eingetragen, schon erledigt) Decide whether the app needs `scope`, as "`scope`" in
      `.agents/skills/lernapps-explainer/references/structure.md` says. Write the choice under "Key decisions".
- [x] Musterseite 1.1 Götterfamilie (kapitel-1/goetterfamilie): Einstieg, Stammbaum-SVG Stufe 1, Erzählung, Wörter für die Übungen, mindestens 4 Übungen mit Rückmeldung
<!-- tasks: pattern (1 added): the one page or screen that is the pattern for the others -->
- [x] **Checkpoint:** the pattern page. Load skill `lernapps-learner-check` and do its learner check on the page. Fix
      what it finds. Then show the creator the page and ask whether the others may follow it. Stop and wait. A
      change: change the pattern first.
      Creator: Musterseite 1.1: Ja, freigegeben – 1.2 bis 1.6 nach diesem Muster.
- [x] Seite 1.2 Griechisch und römisch: Stammbaum Stufe 2, Tabelle, Merke-Kasten Unterschiede, Übungen
- [x] Seite 1.3 Troja: Bildleiste, Kasten Sage oder Geschichte, Stammbaum Helden-Zeile, Sagen-Karte Stufe 1, Übungen
- [x] Seite 1.4 Odysseus: Sagen-Karte mit Weg des Odysseus, Stationen, Übungen
- [x] Seite 1.5 Aenēās: Gemälde Barocci mit Nachweis, Karte mit Weg des Aenēās, Stammbaum Venus bis Iūlus, Übungen
- [x] Seite 1.6 Rōmulus und Remus: Gemälde Rubens mit Nachweis, Stammbaum fertig, Merke 753, Übungen, Rückblick Kapitel 1
<!-- tasks: pages (5 added): the other pages or screens, after the pattern -->
- [x] Update the content guide so that it describes the app as built (`app-content-matches`).
- [x] Run `npx --no -- lernapps check` until it passes.
- [x] Look at every screen and state, at 360 px and on a desktop, as "Look at the app" of skill `lernapps-cli` says.
      Compare each with its sketch.
- [x] Do the whole-app check of skill `lernapps-learner-check`. Fix what it finds and write under "Notes" what you
      fixed.

## Commit

<!--
- Put the app on GitHub, publish it with the creator's yes, then list it. A push to `main` publishes.
- Open the pull requests (to `main`, to the catalog) without asking: they publish nothing.
- The creator asked to stop before publishing (a trial): stop here and say so.
-->

### Tasks

- [x] Load skill `lernapps-explainer-self-assessment`. Add the self-assessment as it says, or write under "Key
      decisions" why the app has none. Commit.
- [x] (skipped: doppelt eingetragen, schon erledigt) Load skill `lernapps-explainer-self-assessment`. Add the self-assessment as it says, or write under "Key
      decisions" why the app has none. Commit.
- [x] Load skill `lernapps-github`. Set up the repository and Pages as it says. Ask for the repository's name and
      every click only the creator can make, in one message.
- [x] Push `work`, open the preview pull request and see its checks to green, as skill `lernapps-github` says.
- [x] **Checkpoint:** publish. Show what the app does and the preview link from the comment "Vorschau der App". Ask
      whether it may go online. Stop and wait for the yes.
      Creator: PR #1 ist gemerged (main = 2f2bcb6, Merge-Commit).
- [x] Load skill `lernapps-commit`. Publish as skill `lernapps-github` says: `work` into `main` as one squash commit,
      the run of `Pages` watched to its end.
- [x] Open the address the job `deploy` printed and confirm that the app shows. Never use a derived address.
- [x] Load skill `lernapps-listing`. Write the entry under "Entry draft" as it says, with the creator's answer to
      "Finding the app".
- [x] Fill the retrospective.
- [ ] Commit this plan on `main` and push it: the listing check and the review read it there.
- [ ] **Checkpoint:** list. Open the listing pull request as skill `lernapps-listing` says, without asking first: the
      pull request is the review. See it to "bestanden", then show the creator the pull request and its result.
- [ ] If the plan changed since its last push, commit it on `main` and push again.

### Entry draft

<!-- YAML valid against the entry schema the listing skill names. Only known values, never invented. -->

```yaml
# entries/latein-goetter-helden.yaml
title: Götter und Helden
subject: latein
grades: [6, 7, 8]
summary: >-
  Du lernst die Götter der Griechen und Römer mit ihren Attributen kennen und folgst den Sagen vom Olymp über den
  Trojanischen Krieg und die Irrfahrten des Odysseus bis zu Aeneas, Romulus und Remus. Ein Stammbaum und eine
  Sagen-Karte wachsen dabei mit. Auf jeder Seite ordnest du zu, bringst Sagen in die richtige Reihenfolge und schreibst
  die lateinischen Namen.
url: https://rdmueller.github.io/latein-goetter-helden/
keywords:
  - Latein Götter
  - griechische und römische Götter
  - Trojanischer Krieg
  - Odyssee
  - Aeneas
  - Romulus und Remus
  - Gründungssage Rom
strand: latein/antike-kultur
creator: { name: "Ralf D. Müller", url: "https://github.com/rdmueller" }
source: https://github.com/rdmueller/latein-goetter-helden
commit: 2f2bcb6fc38fd7317e2b33796342f5d7f2e01cf3
fitness:
  checked: false
  account: false
  install: false
  storage: device
  thirdParty: none
```

## Retrospective

<!-- At the end of Commit, before the listing pull request. Facts, short, no names. Read by review and evals. -->

### Phases reached

commit; Checkpoints Recherche/Plan, Musterseite und Veröffentlichen bestanden; veröffentlicht (main 2f2bcb6, Pages-Lauf grün, Adresse https://rdmueller.github.io/latein-goetter-helden/ geprüft: 6 Seiten und Selbsteinschätzung laden, 360 px ohne Überlauf). Listing-PR öffnet der Creator, nicht der Builder.

### Creator turns after the plan

3: (1) neue Namensregel für alle Latein-Apps (deutsche Formen im Text, „Iuppiter“ las sich als „luppiter“; Optionen nicht immer an derselben Stelle); (2) Freigabe der Musterseite mit Hinweisen zu Plūtō/Dīs Pater und zu den Tooling-Funden; (3) Freigabe zum Veröffentlichen bzw. Merge-Meldung mit Auftrag für Deploy-Prüfung und Entry.

### Where I had to guess

- `npx --yes @lernapps/tooling init` war zuerst vom Auto-Mode-Klassifikator blockiert; Explore und Plan liefen nach dem Fallback von llms.txt. Folge: doppelte Archetyp-Aufgaben im Plan (zwei in Explore bleiben offen, plan hakt keine frühere Phase ab). Init lief später mit dem Kurznamen goetter-helden; der Plan wurde dafür von 01-latein-goetter-helden umbenannt.
- 6 statt 3 Seiten (je Baustein zwei), wegen der 350-Wörter-Grenze (vom Creator bestätigt).
- Reise als Geschichte statt erfundener Kinder (bestätigt).
- Nur Deutsch; kein `scope`; keine Datendatei, keine Komponente.
- Stammbaum und Sagen-Karte als generierte SVGs (`.vibe/tools/`); Karte schematisch nach Längen- und Breitengraden.
- Musterseite: Pluto-Aufgabe ersetzt (vom Bild widerlegt), Zuordnung Attribut ↔ Bereich statt Gott ↔ Bereich.
- Veröffentlicht wurde per Merge-Commit des Menschen, nicht als Squash-Commit wie in skill lernapps-commit.
- Pages-Einstellung nicht selbst prüfbar (Proxy sperrt `repos/…/pages`); Vorschau und Deploy liefen.
- Laufzeit: Zuordnung und Reihenfolge melden nur „n von m“; Button „Sonderzeichen“ auch bei `accents: ok`.
