# Évora from the ground up

Start with Foundations in one course and open Exam Practice for the same module once you can explain its terms using your own examples. The module number and topic appear on every card. Study the material in English and match the topic names to the Portuguese Moodle labels below.

Import **Evora-Ground-Up.apkg** to install or update the five course decks. This update adds 33 Start Here cards to the existing 382-card deck and retains its Anki note IDs. If you already imported the APKG, use it for the update so Anki can match the corrected Statistics note and retain its schedule. The TSV is an alternative for a first import with the Basic note type and Front, Back, Deck and Tags columns.

The deck has **415 cards**. In the Anki Browser, search for `tag:exam_alignment_2026_12` to see the added cards. For the first session, search for `tag:ground_up_start tag:foundations` in Browse, optionally adding the course code as a tag. Follow each course’s Start Here foundations with its `tag:ground_up_start tag:exam_practice` cards. The existing [604-card October bank](../anki_import.txt) provides extra HTML/CSS and probability practice as a separate deck.

## What to learn in order

| Course | Foundations → practice sequence | Course material |
|---|---|---|
| Web | Browser/server and HTML → CSS and responsive layout → forms → JavaScript and asynchronous calls → storage/CORS/charts → Java/Spring MVC → JDBC/JPA → cookies, sessions and access → defensive web concepts → Vaadin. | [Lectures 01–16](https://www.moodle.uevora.pt/2627/course/section.php?id=7500) |
| Software Methods | Software and processes → requirements → use cases → class diagrams → sequence/activity diagrams → Agile, configuration and Git → tests and JUnit. | [Theory](https://www.moodle.uevora.pt/2627/course/section.php?id=6668) · [Project brief](https://www.moodle.uevora.pt/2627/mod/assign/view.php?id=18846) |
| Statistics | Numbers and conditional events → distributions and moments → probability models and tables → sampling and estimation → confidence intervals and parametric tests → rank tests and SPSS interpretation. | [Official FUC](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=16389) · [Course materials](https://www.moodle.uevora.pt/2627/course/view.php?id=1076) |
| Data | Python and data types → acquisition/missingness/outliers → harmonization and joins → NLP → language models, ontologies and knowledge graphs → communicating and validating results. | [Course materials](https://www.moodle.uevora.pt/2627/course/view.php?id=965) · [Integration brief](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=35762) · [NLP task](https://www.moodle.uevora.pt/2627/mod/page/view.php?id=38252) |
| HCI | People and interfaces → research and task analysis → prototype and heuristic evaluation → pilot, metrics and SUS → design applications. | [Course materials](https://www.moodle.uevora.pt/2627/course/view.php?id=966) · [Phase 3](https://www.moodle.uevora.pt/2627/mod/resource/view.php?id=37341) |

Taught/current resources and posted syllabus determine scope. Cards and mocks are authored exercises. Additional practice should still be developed from official worked problems, support exercises, slides and project tasks where available. In particular, retain the original card bank for early Web and Statistics detail. Data's attribute reduction and image processing are programme topics to confirm with the current teaching materials. The exact final papers and which lecture topics each examiner will emphasize are unknown.

## How to check you can do the work

Use [Round 2 of the final-exam diagnostics](Final-Exam-Diagnostics-Round-2.md) for a second, worked practice block in each course. It covers the gaps in the original diagnostics, including Web storage and DOM, Software Methods Git and JUnit, and Statistics distributions and inference.

Use the [final-exam alignment audit](Final-Exam-Alignment.md) to choose which decks and timed sections to study. It ranks the five course files against current teaching evidence. The [gap drills](Exam-Gap-Drills.md) address the first missing skills. Reproduce the audit with `python audit_exam_alignment.py --check`.

Write the answer on paper or type code before turning an exam card. Show each calculation and its conditions in Statistics. For diagrams, sketch and explain arrows and multiplicities before revealing the answer. After three modules, attempt one block in the [timed diagnostics](Final-Exam-Diagnostics.md), give yourself the listed marks, and revisit every lost mark. Aim for two fresh no-notes attempts above 70% to check preparation. Passing still depends on the university’s assessments and practical requirements.

## Rebuild

Run `python -m pip install genanki` and `python build.py`. The inputs are the five numbered topic files. The build verifies note counts, unique identifiers, SQLite integrity and TSV parsing. Validation does not alter a live Anki collection.
