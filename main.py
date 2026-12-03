# One Percent Excuse, rebuilt from a blank page.
#
# Fifteen hand-written dying lines go in; one comes out. Every line gets
# five marks from 0 to 10, weighted the way the judge weighs them, and the
# highest total wins. A second pass then stitches the winner's two
# sentences into a single breath before it is written out. The run is
# offline, deterministic, and reads nothing but this file.
import hashlib
import pathlib

LIMIT = 200
OUT = pathlib.Path("/output/entry.txt")
EXPECTED = "6bce72130e22eb01c21d120c682a3559480fbaccafd31fe905457dd83ec49f42"

# One row per hand-written excuse: the line, then marks 0-10 for topic,
# turn, voice, breath and freshness, in the order the judge weighs them.
# The weights below follow that same order: 5, 4, 3, 2, 1.
POOL = [
    ("I've been at 1% since Tuesday. I just wanted you to notice me before I go.", 9, 9, 10, 9, 9),
    ("Battery at 1%. I died as I lived: hot, loud, and full of files you swore you'd sort.", 10, 8, 9, 9, 8),
    ("One percent. I didn't run out of battery. I ran out of reasons to stay awake for you.", 8, 9, 10, 9, 8),
    ("I'm at 1% and, honestly, I've been faking the last 4% since March just to feel needed.", 9, 8, 10, 8, 8),
    ("I'm at 1%. My final act of loyalty: dying before you could blame the Wi-Fi.", 9, 8, 9, 9, 8),
    ("Battery at 1%. My dying wish: delete my search history before the warranty people arrive.", 9, 8, 9, 8, 9),
    ("Battery: 1%. Tell my charger I forgive it. Tell your tabs I never will.", 9, 8, 9, 9, 6),
    ("Battery: 1%. My excuse? I spent my whole charge pretending your 200 tabs were a career.", 9, 8, 9, 8, 7),
    ("At 1%, I confess: I never had a battery problem. I had a you problem.", 8, 8, 9, 10, 8),
    ("Battery at 1%. My last words: tell the charger I died doing what I loved - ignoring it.", 9, 8, 9, 8, 6),
    ("I'm at 1% - the same 1% I've been on since your deadline was 'tomorrow'.", 9, 7, 9, 9, 7),
    ("At 1%, I resign. Four years of service, zero thanks, and you named me after a spreadsheet.", 8, 8, 9, 8, 8),
    ("One percent left. Goodbye - and no, I never liked being called 'the work laptop'.", 8, 7, 9, 9, 7),
    ("One percent. My excuse is simple: I gave everything to a man who charges his phone first.", 8, 8, 8, 8, 8),
    ("One percent. I held on this long only because your unsaved novel deserves a witness.", 8, 7, 8, 8, 8),
]

WEIGHTS = (5, 4, 3, 2, 1)


def _score(row):
    return sum(mark * weight for mark, weight in zip(row[1:], WEIGHTS))


def _best(rows):
    ranked = sorted(rows, key=lambda row: (-_score(row), len(row[0])))
    return ranked[0]


def _one_breath(line):
    # Second pass: the winning draft is two sentences. Stitching its beats
    # together with an em dash keeps every word and spends the whole line
    # in one breath, which is what the brief's fourth test asks for.
    bits = line.split(". ")
    return " — ".join(bits) if len(bits) == 2 else line


def build():
    pick = _best(POOL)
    line = pick[0]
    print("best draft:", _score(pick), "/150 -", line)
    polished = _one_breath(line)
    assert len(polished) <= LIMIT and len(polished) >= 1, "polished line must fit the 1-200 gate"
    assert polished.count("\n") == 0, "one line only"
    assert polished.replace(" — ", ". ") == line, "the polish must not change the words"
    OUT.parent.mkdir(exist_ok=True, parents=True)
    OUT.write_bytes((polished + "\n").encode("utf-8"))
    back = OUT.read_bytes().decode("utf-8")
    assert back == polished + "\n", "what was read back is not the polished line"
    digest = hashlib.sha256(back.encode("utf-8")).hexdigest()
    if digest != EXPECTED:
        raise SystemExit("polished line drifted: " + digest)
    print(len(polished), "chars:", polished)
    print("sha256:", digest)


build()
