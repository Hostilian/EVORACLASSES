"""Reproduce the evidence and preparation rankings for the Ground Up deck."""

import argparse
from collections import Counter
import csv
from fractions import Fraction
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent
FACETS = ("route", "sitting", "topics", "questions", "marking", "paper")
SCORES = ("concept", "applied", "diagnostic")


def original_cards(path):
    cards = []
    topic = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("@"):
            topic, _, _, *section_tags = map(str.strip, line[1:].split("|"))
            topic = topic.split()[0]
        elif line.strip():
            track, question, answer = line.split("|")
            if not topic or track not in {"F", "E"} or not question.strip() or not answer.strip():
                raise ValueError(f"{path.name}: invalid card")
            cards.append((topic, track, question.strip(), answer.strip(), section_tags))
    return cards


def card_positions(spec):
    positions = set()
    for part in filter(None, spec.split(",")):
        ends = list(map(int, part.split("-")))
        if len(ends) > 2 or not 1 <= ends[0] <= ends[-1]:
            raise ValueError(f"Invalid card reference: {part}")
        positions.update(range(ends[0], ends[-1] + 1))
    return positions


def score(domains, key):
    return Fraction(sum(row[key] for row in domains), 2 * len(domains))


def percent(value):
    return f"{round(100 * value)}%"


def check_and_rank(ledger):
    inputs = ROOT / "Evora-Ground-Up.tsv"
    expected_hash = json.loads((ROOT / "validation.json").read_text(encoding="utf-8"))["hashes"][inputs.name]
    if sha256(inputs.read_bytes()).hexdigest() != expected_hash:
        raise ValueError("TSV checksum differs from the audited deck")
    with inputs.open(encoding="utf-8", newline="") as stream:
        tsv_rows = iter(csv.reader((line for line in stream if not line.startswith("#")), delimiter="\t"))
        results = []
        diagnostics = (ROOT / "Final-Exam-Diagnostics.md").read_text(encoding="utf-8")
        blocks = re.split(r"^## .+$", diagnostics, flags=re.MULTILINE)[1:]
        if len(blocks) != len(ledger["courses"]):
            raise ValueError("Expected one diagnostic block per course")

        for index, (course, block) in enumerate(zip(ledger["courses"], blocks), 1):
            cards = original_cards(ROOT / course["file"])
            question_ids = set(map(int, re.findall(r"^(\d+)\. \*\*\d+ marks\.", block, re.MULTILINE)))
            if question_ids != {1, 2, 3, 4} or set(course["final"]) != set(FACETS):
                raise ValueError(f"{course['code']}: incomplete diagnostic or evidence facets")
            referenced = set()
            counts = Counter()
            for position, (topic, track, question, answer, section_tags) in enumerate(cards, 1):
                front, back, deck, tags = next(tsv_rows)
                expected_front = f"[{course['code']} {index:02}.{topic}.{position:03}] {escape(question)}"
                expected_track = "01 Foundations" if track == "F" else "02 Exam Practice"
                expected_tag = "foundations" if track == "F" else "exam_practice"
                if (front != expected_front or not back.startswith(f"{escape(answer)}<br><small>")
                        or not deck.endswith(f"::{expected_track}")
                        or not {expected_tag, *section_tags} <= set(tags.split())):
                    raise ValueError(f"{course['code']}: TSV differs at card {position}")
                counts[track] += 1

            for facet in course["final"].values():
                if facet["level"] not in (0, 1, 2) or (facet["level"] and not facet["sources"]):
                    raise ValueError(f"Invalid evidence level for {course['code']}")
                if not set(facet["sources"]) <= ledger["sources"].keys():
                    raise ValueError(f"Unknown exam evidence source for {course['code']}")

            for row in course["domains"]:
                positions = card_positions(row["cards"])
                if positions and max(positions) > len(cards):
                    raise ValueError(f"{course['code']}: out-of-range card reference")
                if any(row[key] not in (0, 1, 2) for key in SCORES):
                    raise ValueError(f"{course['code']}: invalid preparation score")
                if not positions and (row["concept"] or row["applied"]):
                    raise ValueError(f"{course['code']}: positive card score without a card")
                if row["applied"] and not any(cards[pos-1][1] == "E" for pos in positions):
                    raise ValueError(f"{course['code']}: practice score has no applied card")
                if bool(row["diagnostic"]) != bool(row["questions"]) or not set(row["questions"]) <= question_ids:
                    raise ValueError(f"{course['code']}: invalid diagnostic reference")
                if not row["sources"] or not set(row["sources"]) <= ledger["sources"].keys():
                    raise ValueError(f"{course['code']}: invalid domain evidence")
                referenced.update(positions)

            if referenced != set(range(1, len(cards) + 1)):
                gap = sorted(set(range(1, len(cards) + 1)) - referenced)
                raise ValueError(f"{course['code']}: unmapped cards {gap}")
            broad = [row for row in course["domains"] if not row.get("project_only")]
            core = [row for row in broad if not row.get("catalog_extension")]
            concepts = score(core, "concept")
            applied = score(core, "applied")
            results.append({
                "course": course, "counts": counts, "core_count": len(core),
                "concept": concepts, "applied": applied, "diagnostic": score(core, "diagnostic"),
                "alignment": Fraction(3, 5) * concepts + Fraction(2, 5) * applied,
                "catalog_sensitivity": (3 * score(broad, "concept") + 2 * score(broad, "applied")) / 5,
                "evidence": sum(facet["level"] for facet in course["final"].values()),
            })
        if next(tsv_rows, None) is not None:
            raise ValueError("Unexpected rows at the end of the TSV export")
    return sorted(results, key=lambda row: (-row["alignment"], -row["applied"], row["course"]["code"]))


def links(keys, sources):
    return " · ".join(f"[{sources[key][0]}]({sources[key][1]})" for key in keys)


def make_report(ledger, results):
    lines = [
        "# Ground Up final-exam alignment audit", "",
        f"Evidence checked on **{ledger['as_of']}**. This report scores the current deck and the original timed diagnostics. "
        f"The [original audit](https://github.com/Hostilian/EVORACLASSES/blob/{ledger['baseline_commit']}/study/ground-up/Final-Exam-Alignment.md) "
        "records the prerevision scores.",
        "",
        "The five courses have an established exam route and usable course material. "
        "The checked sources contain no January paper or question-by-question marking scheme. "
        "Statistics has the strongest task-style clues because its lecturer supplied illustrative questions from other units.",
        "",
        "## Course file ranking", "",
        "Alignment measures preparation across the audited topics. The evidence score below measures what the sources establish about the sitting. Actual coverage of January marks and the accuracy of predictions about individual questions are unmeasurable with the available evidence.",
        "",
        "| Rank | Source deck | F/E cards | Core domains | Concepts | Applied Anki | Alignment | Exam evidence /12 |",
        "|---:|---|---:|---:|---:|---:|---:|---:|",
    ]
    for rank, row in enumerate(results, 1):
        course = row["course"]
        counts = row["counts"]
        lines.append(
            f"| {rank} | [{course['name']}]({course['file']}) | {counts['F']}/{counts['E']} | "
            f"{row['core_count']} | {percent(row['concept'])} | {percent(row['applied'])} | "
            f"**{percent(row['alignment'])}** | {row['evidence']}/12 |"
        )
    lines.extend(["", "## Timed diagnostics", "",
                  "| Rank | Course section | Applied topic coverage |",
                  "|---:|---|---:|"])
    ranked_diagnostics = sorted(results, key=lambda row: (-row["diagnostic"], row["course"]["code"]))
    last_score, rank = None, 0
    for place, row in enumerate(ranked_diagnostics, 1):
        if row["diagnostic"] != last_score:
            rank, last_score = place, row["diagnostic"]
        lines.append(f"| {rank} | {row['course']['name']} | {percent(row['diagnostic'])} |")
    sources = ledger["sources"]
    lines.extend(["",
                  "[Final-Exam-Diagnostics.md](Final-Exam-Diagnostics.md) is the highest-value active practice file alongside the topic cards. Each section is a short authored drill with self-marking. Duration and points are local exercise settings.",
                  "",
                  "## Asset roles", "",
                  "| Files | Exam-preparation role |",
                  "|---|---|",
                  "| Five course decks above | Primary recall and applied card bank, ranked by the same rubric. |",
                  "| [Final-Exam-Diagnostics.md](Final-Exam-Diagnostics.md) | Timed application, ranked separately by section. |",
                  f"| [Evora-Ground-Up.tsv](Evora-Ground-Up.tsv) | Import copy of all five sets. The audit checks its {sum(row['counts'].total() for row in results)} questions, answers and track mappings against the card source files. |",
                  "| [README.md](README.md), repository README and Anki import page | Navigation and study instructions. |",
                  "| [build.py](build.py), [validation.json](validation.json) | Export and integrity checks. |",
                  "",
                  "## Method and uncertainty", "",
                  "- The syllabus, current lecturer materials and relevant prior examples define the topics before comparison with cards. The scored domains are equal-weight units chosen for this audit. Actual exam weights are unknown.",
                  "- Give concepts, applied cards and diagnostic questions separate 0–2 ratings. **0** means absent, **1** means partial or a single narrow example, and **2** means representative coverage at the listed topic level. These are qualitative ratings made from the mapped items.",
                  "- Alignment is **60% concepts + 40% applied Anki**. Diagnostics use their own 0–2 ratings. Catalog-only topics and project-only thresholds are excluded from the core denominator. The course sections show sensitivity when catalog-only topics are included.",
                  "- Evidence uses six equally weighted facets. **2** means confirmed for the current route or sitting, **1** means partial or indirect evidence, and **0** means unverified. A course title, project brief or earlier test can support preparation without establishing a January question or its marks.",
                  "- Every card was mapped. The reproducible checks cover the contents and export mapping. They do not measure correctness of every answer or a correlation to exam scores. A direct validation requires a released comparable paper and rubric, and should score methods and marks separately.",
                  "- The 604-card October bank was consulted for known overlap and gaps. Its coverage is outside the scoring denominator.",
                  "",
                  "## Answer and card-design checks", "",
                  "The original audit spot-checked 43 answers, including box sizing, UML relationships, probability and inference calculations, "
                  "join cardinality and SUS scoring. This revision makes Statistics card 47 self-contained with the sample size, mean and standard deviation. "
                  "It preserves that card's original Anki note identifier. Find the added cards with `tag:exam_alignment_2026_12`.",
                  "",
                  "[Exam gap drills](Exam-Gap-Drills.md) address the first five gaps using new scenarios.",
                  ""])

    for row in results:
        course = row["course"]
        lines.extend([f"## {course['name']}", "",
                      f"Alignment including catalog-only topics is **{percent(row['catalog_sensitivity'])}**.",
                      "", "| January facet | Level | What is established | Source |", "|---|---:|---|---|"])
        for facet in FACETS:
            value = course["final"][facet]
            lines.append(f"| {facet.title()} | {value['level']} | {value['summary']} | {links(value['sources'], sources) or '—'} |")
        lines.extend(["", "Card references are one-based positions in the source file, counting only card rows. Q refers to the original timed diagnostic.",
                      "", "| Topic | Cards | Concepts / Applied / Q | Diagnostic | Evidence and gap |",
                      "|---|---|---:|---|---|"])
        for domain in course["domains"]:
            suffix = " (project only)" if domain.get("project_only") else (" (catalog only)" if domain.get("catalog_extension") else "")
            ratings = " / ".join(str(domain[key]) for key in SCORES)
            questions = ", ".join(f"Q{i}" for i in domain["questions"]) or "—"
            note = (domain.get("note", "") + " ").lstrip() + links(domain["sources"], sources)
            lines.append(f"| {domain['topic']}{suffix} | {domain['cards'] or '—'} | {ratings} | {questions} | {note} |")
        lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check the committed report is current without writing it.")
    args = parser.parse_args()
    ledger = json.loads((ROOT / "exam-evidence.json").read_text(encoding="utf-8"))
    results = check_and_rank(ledger)
    report = make_report(ledger, results)
    path = ROOT / "Final-Exam-Alignment.md"
    if args.check:
        if path.read_text(encoding="utf-8") != report:
            raise SystemExit("Exam alignment report is stale. Run python audit_exam_alignment.py.")
    else:
        path.write_text(report, encoding="utf-8", newline="\n")
    for row in results:
        print(f"{row['course']['name']}: {percent(row['alignment'])}, exam evidence {row['evidence']}/12")
    print(f"Verified {sum(row['counts'].total() for row in results)} cards across {len(results)} courses.")


if __name__ == "__main__":
    main()
