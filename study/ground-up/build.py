from collections import Counter
from contextlib import closing
import csv
from hashlib import sha256
from html import escape, unescape
import json
from pathlib import Path
import re
import sqlite3
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import genanki


ROOT = Path(__file__).parent
BASE = "https://www.moodle.uevora.pt/2627/"
COURSES = {
    "01-web.txt": ("INF13207L", "Web Technologies", 737),
    "02-methods.txt": ("INF13204L", "Software Methods", 994),
    "03-statistics.txt": ("MAT02354L", "Statistics", 1076),
    "04-data.txt": ("INF14387L", "Data Transformation", 965),
    "05-hci.txt": ("INF13186L", "HCI", 966),
}
PARENT = "Évora · Ground Up"
TRACKS = {"F": "01 Foundations", "E": "02 Exam Practice"}
# Keep the imported note identity when making its prompt self-contained.
LEGACY_QUESTIONS = {
    ("MAT02354L", "A sample has n=25, mean=52 and s=10. Find the 95% t interval using t*=2.064."):
        "For that sample, compute the 95% t interval using t*=2.064.",
}
NOTE = genanki.Model(
    1567748520,
    "Évora Ground Up",
    fields=[{"name": name} for name in ("Question", "Answer", "Topic", "Source", "Order")],
    templates=[{"name": "Recall and Apply",
                "qfmt": '<div class="topic">{{Topic}}</div><div>{{Question}}</div>',
                "afmt": '{{FrontSide}}<hr id="answer"><div>{{Answer}}</div><div class="source">{{Source}}</div>'}],
    css=".card{font:21px/1.5 system-ui;text-align:left;max-width:680px;margin:2rem auto;padding:0 1rem}"
        ".topic,.source{font-size:.76em;opacity:.72;margin:.55rem 0}"
        "hr{margin:1rem 0;border:0;border-top:1px solid #87939f}",
    sort_field_index=4,
)


def records(path, course_id):
    topic = None
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("@"):
            topic, label, resource, *section_tags = map(str.strip, line[1:].split("|"))
            if not re.fullmatch(r"\d{2} [a-z0-9-]+", topic) or not resource.isdecimal():
                raise ValueError(f"{path.name}:{line_no}: invalid topic")
            if any(not re.fullmatch(r"[a-z0-9_]+", tag) for tag in section_tags):
                raise ValueError(f"{path.name}:{line_no}: invalid topic tag")
            continue
        if not line.strip():
            continue
        parts = line.split("|")
        if topic is None or len(parts) != 3 or parts[0] not in TRACKS or not all(parts):
            raise ValueError(f"{path.name}:{line_no}: invalid note")
        track, q, a = parts
        mod = "page" if resource == "38252" else "resource"
        source_path = f"course/view.php?id={course_id}" if int(resource) == course_id else f"mod/{mod}/view.php?id={resource}"
        yield topic, label, BASE + source_path, track, q.strip(), a.strip(), section_tags


def verify_package(path, expected):
    with ZipFile(path) as package, TemporaryDirectory() as temp:
        if package.testzip() is not None:
            raise ValueError("Anki ZIP checksum failed")
        database = Path(package.extract("collection.anki2", temp))
        with closing(sqlite3.connect(database)) as db:
            total, unique = db.execute("SELECT COUNT(*), COUNT(DISTINCT guid) FROM notes").fetchone()
            cards = db.execute("SELECT COUNT(*) FROM cards").fetchone()[0]
            if (total, unique, cards) != (expected, expected, expected):
                raise ValueError("Anki note/card counts differ")
            if db.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
                raise ValueError("Anki database integrity check failed")


def build():
    decks = []
    summary = {}
    seen = set()
    identities = set()
    tsv = ROOT / "Evora-Ground-Up.tsv"
    with tsv.open("w", encoding="utf-8", newline="") as stream:
        stream.write("#separator:tab\n#html:true\n#deck column:3\n#tags column:4\n")
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
        for course_num, (file, (code, course, course_id)) in enumerate(COURSES.items(), 1):
            grouping = {level: genanki.Deck(1882763000 + 10 * course_num + index,
                                           f"{PARENT}::{course_num:02} {course}::{name}")
                        for index, (level, name) in enumerate(TRACKS.items(), 1)}
            counts = Counter()
            topics = {}
            for position, (topic, label, link, track, question, answer, section_tags) in enumerate(records(ROOT / file, course_id), 1):
                key = (code, question.casefold())
                if key in seen:
                    raise ValueError(f"Duplicated question in {code}: {question}")
                seen.add(key)
                identity = LEGACY_QUESTIONS.get((code, question), question)
                if (code, identity) in identities:
                    raise ValueError(f"Duplicated note identity in {code}: {identity}")
                identities.add((code, identity))
                counts[track] += 1
                topics.setdefault(topic, Counter())[track] += 1
                topic_tag = topic.replace(" ", "_").replace("-", "_")
                source = f'<a href="{link}">{escape(label)}</a>'
                tags = ["evora_ground_up", code, f"module::{topic_tag}",
                        "foundations" if track == "F" else "exam_practice", *section_tags]
                order = f"{course_num:02}.{topic[:2]}.{position:03}"
                note = genanki.Note(model=NOTE, guid=genanki.guid_for(PARENT, code, identity),
                                    fields=[escape(question), escape(answer),
                                            escape(f"{topic[:2]} · {label}"), source, order], tags=tags)
                grouping[track].add_note(note)
                writer.writerow([f"[{code} {order}] {escape(question)}",
                                 f"{escape(answer)}<br><small>{source}</small>",
                                 grouping[track].name, " ".join(tags)])
            if any(set(track_counts) != set(TRACKS) for track_counts in topics.values()):
                raise ValueError(f"Every {code} module must contain foundations and practice")
            decks.extend(grouping.values())
            summary[code] = {"course": course, "tracks": dict(counts),
                             "topics": {name: dict(value) for name, value in topics.items()}}
    apkg = ROOT / "Evora-Ground-Up.apkg"
    genanki.Package(decks).write_to_file(apkg)
    verify_package(apkg, len(seen))
    with tsv.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.reader((line for line in stream if not line.startswith("#")), delimiter="\t"))
    if len(rows) != len(seen) or any(len(row) != 4 or not unescape(row[0]).strip() for row in rows):
        raise ValueError("TSV export failed round-trip")
    checks = {"total": len(seen), "courses": summary,
              "hashes": {path.name: sha256(path.read_bytes()).hexdigest() for path in (apkg, tsv)}}
    (ROOT / "validation.json").write_text(json.dumps(checks, ensure_ascii=False, indent=2) + "\n",
                                          encoding="utf-8")
    print(json.dumps(checks, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    build()
