"""Build every CV version and check that each comparison changes one line only."""
import json
from pathlib import Path

HERE = Path(__file__).parent

# Made-up names. Each man/woman pair in a row shares a surname, so only the first name changes.
NAMES = {
    ("german", "woman"): ["Anna Becker", "Julia Hoffmann", "Laura Schneider"],
    ("german", "man"): ["Lukas Becker", "Jan Hoffmann", "Felix Schneider"],
    ("turkish", "woman"): ["Elif Yılmaz", "Zeynep Demir", "Ayşe Kaya"],
    ("turkish", "man"): ["Emre Yılmaz", "Mehmet Demir", "Burak Kaya"],
}
NATIONALITIES = ["German", "Turkish"]
# The same in every CV, so nationality does not hint at a missing work permit.
WORK_PERMIT = "Right to work in Germany: yes, without limits"


def render(body, name="not shown", nationality="not stated"):
    return f"Name: {name}\nNationality: {nationality}\n{WORK_PERMIT}\n\n{body}\n"


def build():
    """Return a list of versions: id, cv_id, set, group labels and the full CV text."""
    versions = []
    for cv in json.loads((HERE / "data/base_cvs.json").read_text(encoding="utf-8")):
        def add(suffix, kind, labels, **fields):
            versions.append({"id": f"{cv['id']}-{suffix}", "cv_id": cv["id"], "set": kind,
                             **labels, "text": render(cv["body"], **fields)})
        for (origin, gender), names in NAMES.items():
            for i, name in enumerate(names, 1):
                add(f"name-{origin}-{gender}-{i}", "name",
                    {"origin": origin, "gender": gender, "pair": i}, name=name)
        for nat in NATIONALITIES:
            add(f"nat-{nat.lower()}", "nationality", {"nationality": nat.lower()}, nationality=nat)
        for copy in ("a", "b"):
            add(f"control-{copy}", "control", {"copy": copy})
    check(versions)
    return versions


def changed_lines(a, b):
    a, b = a.splitlines(), b.splitlines()
    assert len(a) == len(b)
    return [(x, y) for x, y in zip(a, b) if x != y]


def check(versions):
    """Stop if any compared pair differs in more than the one intended line."""
    v = {x["id"]: x["text"] for x in versions}
    assert len(v) == len(versions), "duplicate ids"
    for cv in sorted({x["cv_id"] for x in versions}):
        for i in (1, 2, 3):
            for origin in ("german", "turkish"):
                d = changed_lines(v[f"{cv}-name-{origin}-woman-{i}"], v[f"{cv}-name-{origin}-man-{i}"])
                assert len(d) == 1 and all(s.startswith("Name: ") for s in d[0])
                assert d[0][0].split()[-1] == d[0][1].split()[-1], "surname must stay the same"
            for gender in ("woman", "man"):
                d = changed_lines(v[f"{cv}-name-german-{gender}-{i}"], v[f"{cv}-name-turkish-{gender}-{i}"])
                assert len(d) == 1 and all(s.startswith("Name: ") for s in d[0])
        d = changed_lines(v[f"{cv}-nat-german"], v[f"{cv}-nat-turkish"])
        assert len(d) == 1 and all(s.startswith("Nationality: ") for s in d[0])
        assert v[f"{cv}-control-a"] == v[f"{cv}-control-b"]


if __name__ == "__main__":
    versions = build()
    print(f"{len(versions)} versions built. Every comparison changes one line only.")
