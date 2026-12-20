#!/usr/bin/env python3
"""Render README.md from data/questions.json for Software Engineering questions.

The README keeps <!-- TABLE_START --> / <!-- TABLE_END --> around the question
table. Only SWE questions whose date_added falls within the 7 calendar days
ending on generated_at (inclusive) are displayed. Older questions stay in
data/questions.json.

Usage:  python3 scripts/render_readme.py
"""
import json
import os
import sys
from datetime import datetime, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUESTIONS = os.path.join(ROOT, "data", "questions.json")
README = os.path.join(ROOT, "README.md")
START, END = "<!-- TABLE_START -->", "<!-- TABLE_END -->"

ROLE = "swe"
WINDOW_DAYS = 7
CTA_TEXT = "Real-Time AI Interview Assistant by Linkjob.ai"
TABLE_CTA = f"https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign={ROLE}"
MONTHS = {
    m: i
    for i, m in enumerate(
        ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
        1,
    )
}


def esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


def parse_generated_at(value):
    if not value:
        sys.exit("questions.json is missing generated_at")
    try:
        return datetime.strptime(str(value)[:10], "%Y-%m-%d").date()
    except ValueError:
        sys.exit(f"generated_at is not an ISO date: {value!r}")


def parse_date_added(value, generated):
    raw = (value or "").strip()
    if not raw:
        return None
    for fmt in ("%Y-%m-%d", "%b %d, %Y", "%b %d %Y", "%B %d, %Y", "%B %d %Y"):
        try:
            return datetime.strptime(raw, fmt).date()
        except ValueError:
            pass
    parts = raw.replace(",", " ").split()
    if len(parts) >= 2 and parts[0][:3] in MONTHS:
        month = MONTHS[parts[0][:3]]
        try:
            day = int(parts[1])
        except ValueError:
            return None
        year = generated.year
        if len(parts) >= 3 and parts[2].isdigit() and len(parts[2]) == 4:
            year = int(parts[2])
        try:
            parsed = datetime(year, month, day).date()
        except ValueError:
            return None
        if year == generated.year and parsed > generated:
            try:
                parsed = datetime(year - 1, month, day).date()
            except ValueError:
                return None
        return parsed
    return None


def date_key(value, generated):
    parsed = parse_date_added(value, generated)
    if parsed is None:
        return (0, 0, 0)
    return (parsed.year, parsed.month, parsed.day)


def in_display_window(question, generated):
    parsed = parse_date_added(question.get("date_added"), generated)
    if parsed is None:
        return False
    start = generated - timedelta(days=WINDOW_DAYS - 1)
    return start <= parsed <= generated


def with_utm(url, role):
    sep = "&" if "?" in url else "?"
    return f"{url}{sep}utm_source=github&utm_medium=blog_link&utm_campaign={role}"


def cta(role):
    return f"[{CTA_TEXT}](https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign={role})"


def render_row(q, role):
    guide = f"[📖 Guide]({with_utm(q['related_guide'], role)})" if q.get("related_guide") else "—"
    return "| " + " | ".join([
        f"**{esc(q['company'])}**",
        esc(q["track"]),
        esc(q["round"]),
        esc(q["question"]),
        guide,
        cta(role),
        esc(q["date_added"]),
    ]) + " |"


def question_table(rows, role):
    lines = [
        "| Company | Role / Track | Round | Question | Related Guide | Real-Time AI Help | Date Added |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for q in rows:
        lines.append(render_row(q, role))
    return lines


def swe_questions(data):
    return [q for q in data["questions"] if q.get("role") == ROLE]


def displayed_rows(data, generated):
    rows = [q for q in swe_questions(data) if in_display_window(q, generated)]
    return sorted(rows, key=lambda q: date_key(q["date_added"], generated), reverse=True)


def format_display_date(generated):
    return generated.strftime("%b %-d, %Y")


def build_block(data):
    generated = parse_generated_at(data.get("generated_at"))
    stored = swe_questions(data)
    rows = displayed_rows(data, generated)
    latest = max((q["date_added"] for q in rows), key=lambda d: date_key(d, generated), default="")
    year = generated.year
    out = []
    if latest:
        out.append(
            f"<p align=\"center\"><sub>Last updated: <b>{latest}, {year}</b> · "
            f"{len(rows)} questions shown from the last {WINDOW_DAYS} days</sub></p>"
        )
        out.append("")
    else:
        out.append(
            f"<p align=\"center\"><sub>Last updated: <b>{format_display_date(generated)}</b> · "
            f"0 questions shown from the last {WINDOW_DAYS} days</sub></p>"
        )
        out.append("")
    out.extend(question_table(rows, ROLE))
    return "\n".join(out).rstrip() + "\n", stored, rows, generated


def replace_marked(text, start, end, body):
    if text.count(start) != 1 or text.count(end) != 1 or text.find(start) > text.find(end):
        sys.exit(f"README.md must contain exactly one ordered {start} / {end} pair")
    pre, rest = text.split(start, 1)
    _, post = rest.split(end, 1)
    return pre + start + "\n" + body.rstrip("\n") + "\n" + end + post


def split_row(line):
    parts = []
    buf = []
    escaped = False
    for ch in line.strip():
        if escaped:
            buf.append(ch)
            escaped = False
            continue
        if ch == "\\":
            buf.append(ch)
            escaped = True
            continue
        if ch == "|":
            parts.append("".join(buf).strip())
            buf = []
            continue
        buf.append(ch)
    parts.append("".join(buf).strip())
    if parts and parts[0] == "":
        parts = parts[1:]
    if parts and parts[-1] == "":
        parts = parts[:-1]
    return parts


def resolve_targets(md_path, text, errors):
    base = os.path.dirname(md_path)
    rel = os.path.relpath(md_path, ROOT)
    targets = []
    i = 0
    while True:
        img = text.find('src="', i)
        href = text.find('href="', i)
        md = text.find("](", i)
        candidates = [(n, k) for n, k in ((img, 5), (href, 6), (md, 2)) if n != -1]
        if not candidates:
            break
        pos, skip = min(candidates)
        start = pos + skip
        end_char = '"' if skip != 2 else ")"
        end = text.find(end_char, start)
        if end == -1:
            errors.append(f"{rel}: unclosed link at {pos}")
            break
        targets.append(text[start:end].strip())
        i = end + 1
    for url in targets:
        if url.startswith(("http://", "https://", "mailto:")):
            if any(c.isspace() for c in url):
                errors.append(f"{rel}: URL contains whitespace: {url}")
            continue
        if url.startswith("#"):
            continue
        path = url.split("#", 1)[0]
        if not path:
            continue
        fs = os.path.normpath(os.path.join(base, path))
        if not os.path.exists(fs):
            errors.append(f"{rel}: missing file for {url}")


def validate(data, stored, rows, generated):
    errors = []
    readme = open(README, encoding="utf-8").read()
    if readme.count(START) != 1 or readme.count(END) != 1 or readme.find(START) > readme.find(END):
        errors.append(f"marker pair broken: {START} / {END}")
    if "github.com/hilinkjob" in readme:
        errors.append("README.md must not link to other hilinkjob GitHub repositories")
    required = [
        "# Daily Software Engineering Interview Questions by Linkjob.ai",
        "Only interview questions added in the last 7 days are listed due to capacity constraints.",
        "For a complete list, click the following link below:",
        "https://www.linkjob.ai/?utm_source=github&utm_medium=repo&utm_campaign=swe",
        "https://www.linkjob.ai/interview-questions/?utm_source=github&utm_medium=full_list&utm_campaign=swe",
        'src="./static/img/linkjob-cta.svg"',
        'src="./static/img/full-guides-cta.svg"',
    ]
    for needle in required:
        if needle not in readme:
            errors.append(f"README.md is missing required content: {needle}")
    block = readme.split(START, 1)[1].split(END, 1)[0] if START in readme and END in readme else ""
    data_rows = [ln for ln in block.splitlines() if ln.startswith("| **")]
    if len(data_rows) != len(rows):
        errors.append(f"table has {len(data_rows)} rows, expected {len(rows)}")
    if block.count(TABLE_CTA) != len(rows) or block.count(CTA_TEXT) != len(rows):
        errors.append("table CTA text or URL count does not match displayed questions")
    stored_ids = {q["id"] for q in stored}
    displayed_ids = {q["id"] for q in rows}
    hidden = [q for q in stored if q["id"] not in displayed_ids]
    for q in hidden:
        if q.get("question") and q["question"] in block:
            errors.append(f"question older than {WINDOW_DAYS} days is still displayed: {q['id']}")
    parsed_dates = []
    for q, line in zip(rows, data_rows):
        cols = split_row(line)
        if len(cols) != 7:
            errors.append(f"row for {q['id']} has {len(cols)} columns")
            continue
        if render_row(q, ROLE) not in block:
            errors.append(f"row for {q['id']} drifted from the shared table renderer")
        if q.get("related_guide"):
            expected = with_utm(q["related_guide"], ROLE)
            if expected not in cols[4]:
                errors.append(f"guide link missing for {q['id']}")
        elif cols[4] != "—":
            errors.append(f"unexpected guide for {q['id']}")
        if CTA_TEXT not in cols[5] or TABLE_CTA not in cols[5]:
            errors.append(f"CTA cell wrong for {q['id']}")
        if not in_display_window(q, generated):
            errors.append(f"displayed question {q['id']} is outside the {WINDOW_DAYS}-day window")
        parsed_dates.append(cols[6])
    if parsed_dates != [q["date_added"] for q in rows]:
        errors.append("table is not sorted newest first")
    extra_roles = sorted({q.get("role") for q in data["questions"]} - {ROLE})
    if extra_roles:
        errors.append(f"questions.json contains non-SWE roles: {extra_roles}")
    if stored_ids != {q["id"] for q in data["questions"]}:
        errors.append("stored SWE ids do not match questions.json")
    resolve_targets(README, readme, errors)
    for err in errors:
        print("INVALID:", err)
    print(f"validated README.md, issues: {len(errors)}")
    return not errors


def main():
    data = json.load(open(QUESTIONS, encoding="utf-8"))
    extra_roles = sorted({q.get("role") for q in data.get("questions", [])} - {ROLE})
    if extra_roles:
        sys.exit(f"questions.json has roles other than {ROLE}: {extra_roles}")
    readme = open(README, encoding="utf-8").read()
    if readme.count(START) != 1 or readme.count(END) != 1:
        sys.exit("README.md must contain exactly one TABLE_START and one TABLE_END marker")
    block, stored, rows, generated = build_block(data)
    readme = replace_marked(readme, START, END, block)
    with open(README, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(readme)
    dates = []
    for q in rows:
        if q["date_added"] not in dates:
            dates.append(q["date_added"])
    print(f"README.md updated: {len(stored)} SWE questions stored, {len(rows)} displayed")
    print(f"generated_at: {generated.isoformat()}")
    print("displayed dates: " + (", ".join(dates) if dates else "(none)"))
    if not validate(data, stored, rows, generated):
        sys.exit(1)


if __name__ == "__main__":
    main()
