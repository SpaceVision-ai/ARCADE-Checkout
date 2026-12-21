"""Check the release figures quoted in the documentation against docs/release_summary.json.

release_summary.json is written from the released datasets when a release is built. This script
reads every Markdown file of the repository (the samples excepted; in a CHANGELOG only the
section of this release), finds the figures that the
documentation quotes for a dataset (episodes, passing, rejected, splits, failed rules, steps, sizes,
frames, events, language tasks) and reports every one that differs from the summary.

    python docs/check_release_numbers.py          # exit status 1 if a figure differs
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
S = json.loads((ROOT / "docs" / "release_summary.json").read_text())
ROBOTS = ("ffw_sh5", "ur10e_2f140", "g1_dex3")
KEYS = [("ARCADE-Checkout-Human", "human"), ("ARCADE-Checkout-FFW-SH5", "ffw_sh5"), ("ARCADE-Checkout-UR10e", "ur10e_2f140"), ("ARCADE-Checkout-G1", "g1_dex3"), ("FFW-SH5", "ffw_sh5"), ("FFW_SH5", "ffw_sh5"), ("UR10e", "ur10e_2f140"), ("UR10E", "ur10e_2f140"), ("G1", "g1_dex3")]
FILE_DEFAULT = {"RETARGETING_FFW_SH5.md": "ffw_sh5", "RETARGETING_UR10E.md": "ur10e_2f140", "RETARGETING_G1.md": "g1_dex3"}
N = r"(\d[\d,]*)"


def num(s):
    return int(s.replace(",", ""))


def mb(quoted, size):
    """A size in whole MB may be rounded either way."""
    return quoted if abs(quoted - size) < 1 else round(size)


def segments(line, default):
    """Split a line at dataset names; each piece is attributed to the last name before it."""
    hits = sorted((m.start(), ds) for k, ds in KEYS for m in re.finditer(r"(?<![\w-])" + re.escape(k) + r"(?![\w])", line))
    if not hits:
        return [(default, line)]
    out = [(default, line[:hits[0][0]])] if hits[0][0] > 0 else []
    for i, (p, ds) in enumerate(hits):
        out.append((ds, line[p:hits[i + 1][0] if i + 1 < len(hits) else len(line)]))
    return out


def claims(ds, seg):
    """(name, quoted, expected) for every figure of dataset ds found in seg."""
    d = S.get(ds) if ds else None
    out = []
    for m in re.finditer(N + r"\*{0,2} pass the quality check", seg):
        out.append(("human passed", num(m.group(1)), S["human"]["passed"]))
    for m in re.finditer(N + r" of " + N + r" pass\b", seg):
        if d: out += [(ds + " passed", num(m.group(1)), d["passed"]), (ds + " episodes", num(m.group(2)), d["episodes"])]
    for m in re.finditer(N + r" episodes \((?:\*\*)?" + N + r"(?:\*\*)? pass", seg):
        if d: out += [(ds + " episodes", num(m.group(1)), d["episodes"]), (ds + " passed", num(m.group(2)), d["passed"])]
    h = S["human"]; k = h.get("task_kinds_passing", {})   # phrases only the human data uses, wherever they stand
    for m in re.finditer(r"(\d+(?:\.\d+)?) min(?:utes)? of unique session time", seg):
        out.append(("human unique minutes", float(m.group(1)), h["unique_minutes"]))
    for m in re.finditer(N + r" frames at 19\.94 fps", seg):
        out.append(("human unique frames", num(m.group(1)), h["unique_session_frames"]))
    for m in re.finditer(N + r" hand-to-hand passes, " + N + r" both-hands holds, " + N + r" one-hand", seg):
        out += [("human passes", num(m.group(1)), k.get("pass")), ("human both-hands holds", num(m.group(2)), k.get("both_hands")),
                ("human one-hand", num(m.group(3)), k.get("one_hand"))]
    if not d:
        return out
    for m in re.finditer(r"\*{0,2}" + N + r"\*{0,2} pass the robot-side check", seg):
        if ds in ROBOTS: out.append((ds + " passed", num(m.group(1)), d["passed"]))
    for m in re.finditer(r"\*{0,2}" + N + r"\*{0,2} episodes released", seg):
        out.append((ds + " episodes", num(m.group(1)), d["episodes"]))
    for m in re.finditer(r"the " + N + r" (?:others|failing episodes) are (?:in )?the `rejected`", seg):
        out.append((ds + " rejected", num(m.group(1)), d["rejected"]))
    if "splits" in d:
        sp = d["splits"]
        for m in re.finditer(r"train " + N + r"(?: /|,) val " + N + r"(?: /|,| and) test " + N, seg):
            out += [(ds + " train", num(m.group(1)), sp["train"]), (ds + " val", num(m.group(2)), sp["val"]), (ds + " test", num(m.group(3)), sp["test"])]
        for m in re.finditer(r"\(\+" + N + r" boundary\)|with " + N + r" boundary episodes|boundary " + N + r"\b", seg):
            out.append((ds + " boundary", num(next(g for g in m.groups() if g)), sp["boundary"]))
        for m in re.finditer(r"rejected " + N + r"\b", seg):
            out.append((ds + " rejected", num(m.group(1)), sp["rejected"]))
        for m in re.finditer(r"(\d+) steps per episode|" + N + r" / " + N + r" / " + N + r" steps per episode", seg):
            if m.group(2): out += [(ds + " steps min/median/max", tuple(num(m.group(i)) for i in (2, 3, 4)), tuple(d["steps_per_episode"][k] for k in ("min", "median", "max")))]
        for m in re.finditer(N + r" steps at 20 fps|all but \d+ of (?:the )?" + N + r" steps", seg):
            out.append((ds + " steps", num(next(g for g in m.groups() if g)), d["steps"]))
        for m in re.finditer(r"\(" + N + r" in the passing episodes\)|passing episodes have " + N + r" steps", seg):
            out.append((ds + " steps passing", num(next(g for g in m.groups() if g)), d["steps_passing"]))
        for m in re.finditer(r"LeRobot " + N + r" MB \(v3\.0\) / " + N + r" MB \(v2\.1\)", seg):
            out += [(ds + " size v3.0 MB", num(m.group(1)), mb(num(m.group(1)), d["size_mb"]["lerobot_v3.0"])), (ds + " size v2.1 MB", num(m.group(2)), mb(num(m.group(2)), d["size_mb"]["lerobot_v2.1"]))]
        for m in re.finditer(r"raw outputs " + N + r" MB", seg):
            out.append((ds + " size raw MB", num(m.group(1)), mb(num(m.group(1)), d["size_mb"]["raw"])))
        for m in re.finditer(r"pass the robot-side check\), " + N + r" MB", seg):   # a LeRobot v3.0 size after the counts
            out.append((ds + " size v3.0 MB", num(m.group(1)), mb(num(m.group(1)), d["size_mb"]["lerobot_v3.0"])))
        for m in re.finditer(N + r" language tasks(?: \(" + N + r" among the passing)?", seg):
            out.append((ds + " language tasks", num(m.group(1)), d["language_tasks"]))
            if m.group(2): out.append((ds + " language tasks passing", num(m.group(2)), d["language_tasks_passing"]))
    for m in re.finditer(r"\| " + N + r" \| " + N + r" \((?:robot-side|quality) check\) \| " + N + r" \|", seg):
        out += [(ds + " episodes", num(m.group(1)), d["episodes"]), (ds + " passed", num(m.group(2)), d["passed"]), (ds + " rejected", num(m.group(3)), d["rejected"])]
    for m in re.finditer(r"\| pass the check \| " + N + r" \|", seg):
        out.append((ds + " passed", num(m.group(1)), d["passed"]))
    for m in re.finditer(r"\| fail the check \(the `rejected` split\) \| " + N + r" \|", seg):
        out.append((ds + " rejected", num(m.group(1)), d["rejected"]))
    for m in re.finditer(r"rule counts add up to more than " + N, seg):
        out.append((ds + " rejected", num(m.group(1)), d["rejected"]))
    for m in re.finditer(r"passing \(" + N + r" episodes\)", seg):
        out.append((ds + " passed", num(m.group(1)), d["passed"]))
    for m in re.finditer(r"output steps at 20 fps \| " + N + r" \| " + N + r" \|", seg):
        out += [(ds + " steps", num(m.group(1)), d["steps"]), (ds + " steps passing", num(m.group(2)), d["steps_passing"])]
    for m in re.finditer(r"\| `[a-z0-9_]+` \| \d+-D \| " + N + r" \| " + N + r" \| `samples/", seg):
        out += [(ds + " episodes", num(m.group(1)), d["episodes"]), (ds + " passed", num(m.group(2)), d["passed"])]
    rules = d.get("failed_rules", {})
    for m in re.finditer(r"`([a-z_]+)`(?: \||:)? " + N + r"\b(?! (?:mm|steps|frames|°|deg|%))", seg):
        if m.group(1) in rules:
            out.append((ds + " rule " + m.group(1), num(m.group(2)), rules[m.group(1)]))
    for m in re.finditer(r"fail `([a-z_]+)` \| " + N, seg):
        out.append((ds + " rule " + m.group(1), num(m.group(2)), rules.get(m.group(1), 0)))
    if ds == "human":
        for m in re.finditer(N + r" episode frames", seg):
            out.append(("human episode frames", num(m.group(1)), d["episode_frames"]))
        for m in re.finditer(N + r" unique (?:session )?frames", seg):
            out.append(("human unique frames", num(m.group(1)), d["unique_session_frames"]))
        for m in re.finditer(N + r"\*{0,2} grasp/release events", seg):
            out.append(("human events", num(m.group(1)), d["events"]))
    return out


def check_file(path):
    rel = path.relative_to(ROOT).as_posix()
    default = FILE_DEFAULT.get(path.name) or ("human" if rel.startswith("human/") else None)
    section, bad, stack = default, [], []
    lines = path.read_text().splitlines()
    if "CHANGELOG" in path.name:   # only the section of this release: older sections quote older releases
        lines = lines[:next((k for k, l in enumerate(lines) if l.startswith("## ") and k > lines.index(next(x for x in lines if x.startswith("## ")))), len(lines))]
    for i, line in enumerate(lines, 1):
        if line.startswith("#"):   # a heading names its dataset; a sub-heading without one keeps its parent's
            lv = len(line) - len(line.lstrip("#")); hs = [ds for k, ds in KEYS if re.search(r"(?<![\w-])" + re.escape(k) + r"(?![\w])", line)]
            stack = [(l_, d_) for l_, d_ in stack if l_ < lv]
            section = hs[0] if len(set(hs)) == 1 else (stack[-1][1] if stack else default); stack.append((lv, section))
            continue
        if re.search(r"\bsamples?\b(?!/)|samples/arcade_human_sample", line, re.I) or "repository now" in line or "directory now" in line or "1.0.0" in line or "before)" in line:
            continue                                   # sample figures and the history in the changelogs
        for m in re.finditer(r"(\*{0,2})" + N + r"(\*{0,2}) episodes pass the check on all three robots", line):
            if num(m.group(2)) != S["all_three_robots_pass"]: bad.append((rel, i, "all three robots", num(m.group(2)), S["all_three_robots_pass"]))
        for ds, seg in segments(line, section):
            for name, q, e in claims(ds, seg):
                if q != e: bad.append((rel, i, name, q, e))
    text = "\n".join(lines)   # a figure wrapped onto the next line
    for m in re.finditer(r"(\d+)\*{0,2}\s*\n\s*(?:episodes\s+)?pass the check on all three|(\d+) episodes\s*\n\s*pass the check on all three", text):
        q = int(m.group(1) or m.group(2))
        if q != S["all_three_robots_pass"]: bad.append((rel, text[:m.start()].count("\n") + 1, "all three robots", q, S["all_three_robots_pass"]))
    return bad


if __name__ == "__main__":
    files = [p for p in ROOT.rglob("*.md") if "samples" not in p.parts and ".git" not in p.parts]
    bad = [b for p in sorted(files) for b in check_file(p)]
    for rel, i, name, q, e in bad:
        print(f"{rel}:{i}: {name}: the text says {q}, the release has {e}")
    print(f"{len(files)} files, {len(bad)} figures differ from docs/release_summary.json")
    sys.exit(1 if bad else 0)
