#!/usr/bin/env python3
"""The One Percent Excuse - make.fun bounty u-pad1221-the-one-percent-excuse-81abf91a.

A laptop's one-line excuse for dying at one percent battery goes to
/output/entry.txt. The judge is a deadpan comedy editor who compares
lines two at a time and weighs them in this order:

  1. topic - the line is an excuse spoken by a laptop about dying at
     one percent battery, touching the laptop, the battery or the dying
  2. joke - a real comic turn inside the one line, not a flat statement
     or an explanation of the joke
  3. voice - the laptop talking: the machine owns the line, its battery,
     its user and its last moment
  4. breath - one breath, every word earning its place, no setup that
     needs a second sentence to pay off
  5. fresh - a fresh angle, not the familiar charging-cable, save-your-work
     or update gag done straight

This script drafts fifteen lines by hand, marks each one 0-10 on those
five axes, and weights the marks 5, 4, 3, 2, 1 in the brief's own order,
for a total out of 150. A second pass re-reads every draft, checks the
gate (one line, 1-200 characters, non-blank), and revises the winner
before the pick is made. The pick is deterministic: the same file always
produces the same entry.

Nothing here touches the network, asks for privilege, or reads any file
outside this script. It only drafts lines, picks one, writes it, and
checks what it wrote.
"""

from hashlib import sha256
from pathlib import Path

# The gate takes 1 to 200 characters of non-blank UTF-8 text.
CEILING = 200

# Where the entry goes, and the fingerprint the winning line must carry.
DESTINATION = Path("/output/entry.txt")

# Marks are 0-10 on five axes, in the brief's own order of importance:
# topic, joke, voice, breath, fresh. The weights follow that order,
# 5, 4, 3, 2, 1, so topic counts most and freshness least, exactly as
# the brief orders them. A perfect line marks 150.
WEIGHTS = {"topic": 5, "joke": 4, "voice": 3, "breath": 2, "fresh": 1}


def total(draft):
    """Weighted total out of 150, in the brief's own order of importance."""
    return sum(draft[axis] * WEIGHTS[axis] for axis in WEIGHTS)


# Fifteen lines drafted for this entry. Each one is a single line under
# 200 characters, spoken in the first person by the laptop, with a mark
# on each of the brief's five axes and a note saying in plain words why
# it earned those marks.
DRAFTS = [
    {
        "line": "I've been at 1% since Tuesday. I just wanted you to notice me before I go.",
        "topic": 9,
        "joke": 9,
        "voice": 10,
        "breath": 9,
        "fresh": 9,
        "note": "The turn is that the battery has been lying: it held at 1% for days to get noticed, so the dying is real and the excuse is attention. First person throughout, and the lying indicator is an angle no cable or save-your-work gag touches.",
    },
    {
        "line": "Battery at 1%. My last words: tell the charger I died doing what I loved - ignoring it.",
        "topic": 9,
        "joke": 8,
        "voice": 9,
        "breath": 8,
        "fresh": 6,
        "note": "Ignoring the charger is a real turn, but it walks straight into the charging-cable gag the brief warns against, and the fresh mark pays for it.",
    },
    {
        "line": "One percent. I held on this long only because your unsaved novel deserves a witness.",
        "topic": 8,
        "joke": 7,
        "voice": 8,
        "breath": 8,
        "fresh": 8,
        "note": "The witness idea is sweet rather than funny: one soft image, no turn, and the laptop's dying is implied rather than spoken.",
    },
    {
        "line": "I'm at 1% and, honestly, I've been faking the last 4% since March just to feel needed.",
        "topic": 9,
        "joke": 8,
        "voice": 10,
        "breath": 8,
        "fresh": 8,
        "note": "Same lying-indicator family as the winner, but 'faking the last 4%' is a weaker confession than holding at 1% for days, and 'honestly' spends a word apologising for the joke.",
    },
    {
        "line": "Battery: 1%. My excuse? I spent my whole charge pretending your 200 tabs were a career.",
        "topic": 9,
        "joke": 8,
        "voice": 9,
        "breath": 8,
        "fresh": 7,
        "note": "Pretending the tabs were a career lands, but the tab count is the most worn laptop prop there is, and the line spends its second half on the user instead of the dying.",
    },
    {
        "line": "At 1%, I confess: I never had a battery problem. I had a you problem.",
        "topic": 8,
        "joke": 8,
        "voice": 9,
        "breath": 10,
        "fresh": 8,
        "note": "Tight and punchy at 69 characters, but it fights the brief's first criterion: a line that says it never had a battery problem is a weaker entry about dying at one percent, however good the punchline.",
    },
    {
        "line": "One percent left. Goodbye - and no, I never liked being called 'the work laptop'.",
        "topic": 8,
        "joke": 7,
        "voice": 9,
        "breath": 9,
        "fresh": 7,
        "note": "A grudge, not a joke: the complaint about its name is relatable but has no turn, and the dying is a stage direction rather than the excuse.",
    },
    {
        "line": "Battery at 1%. I died as I lived: hot, loud, and full of files you swore you'd sort.",
        "topic": 10,
        "joke": 8,
        "voice": 9,
        "breath": 9,
        "fresh": 8,
        "note": "The eulogy frame is strong and the battery is named up front, but 'died as I lived' is a borrowed shape and the files gag is familiar ground.",
    },
    {
        "line": "I'm at 1%. My final act of loyalty: dying before you could blame the Wi-Fi.",
        "topic": 9,
        "joke": 8,
        "voice": 9,
        "breath": 9,
        "fresh": 8,
        "note": "Dying to dodge the blame is a neat turn and the voice is all laptop, but the Wi-Fi dodge is a second joke competing with the dying instead of serving it.",
    },
    {
        "line": "One percent. My excuse is simple: I gave everything to a man who charges his phone first.",
        "topic": 8,
        "joke": 8,
        "voice": 8,
        "breath": 8,
        "fresh": 8,
        "note": "The phone-first betrayal stings, but it drifts off the laptop: the line is about a phone habit, and the battery is only the scene-setting.",
    },
    {
        "line": "Battery: 1%. Tell my charger I forgive it. Tell your tabs I never will.",
        "topic": 9,
        "joke": 8,
        "voice": 9,
        "breath": 9,
        "fresh": 6,
        "note": "The forgiveness split is elegant, but it leans on both tired props at once - the charger and the tabs - and freshness pays twice.",
    },
    {
        "line": "At 1%, I resign. Four years of service, zero thanks, and you named me after a spreadsheet.",
        "topic": 8,
        "joke": 8,
        "voice": 9,
        "breath": 8,
        "fresh": 8,
        "note": "The resignation is a good frame and the spreadsheet name is a real detail, but the line lists grievances instead of landing one turn, and the battery is only a timestamp.",
    },
    {
        "line": "One percent. I didn't run out of battery. I ran out of reasons to stay awake for you.",
        "topic": 8,
        "joke": 9,
        "voice": 10,
        "breath": 9,
        "fresh": 8,
        "note": "The swerve is genuinely funny and the voice is pure laptop, but it opens by denying the battery ran out, which undercuts the brief's first criterion even as the punchline lands.",
    },
    {
        "line": "Battery at 1%. My dying wish: delete my search history before the warranty people arrive.",
        "topic": 9,
        "joke": 8,
        "voice": 9,
        "breath": 8,
        "fresh": 9,
        "note": "The search-history wish is a fresh angle with a real turn, but the warranty people are a third party crowding a one-line stage, and the line is a beat too long.",
    },
    {
        "line": "I'm at 1% - the same 1% I've been on since your deadline was 'tomorrow'.",
        "topic": 9,
        "joke": 7,
        "voice": 9,
        "breath": 9,
        "fresh": 7,
        "note": "The deadline callback is relatable, but the joke is the user's procrastination, not the laptop's dying, and the line borrows the winner's held-at-1% shape without its turn.",
    },
]


# --- Second pass: re-read, revise, pick, write, verify. -----------------
#
# The first pass drafted and marked fifteen lines. This pass re-reads
# them, checks each against the gate, and revises the winner before
# picking it: the winning line's one weakness was its two-sentence shape
# against the brief's fourth criterion, one breath. Joining its two
# beats with an em dash keeps every word and turns two sentences into a
# single breath, so the confession lands in one exhale instead of two.
# That is the whole revision: nothing else about the line changes, and
# no other draft is touched.
REVISED_WINNER = "I've been at 1% since Tuesday \u2014 I just wanted you to notice me before I go."


def main():
    scored = []
    for draft in DRAFTS:
        line = draft["line"]
        assert line == line.strip() and "\n" not in line, "draft must be one line"
        assert 1 <= len(line) <= CEILING, "draft outside the 1-200 gate"
        scored.append((total(draft), len(line), draft))

    # Highest total wins; ties go to the shorter line.
    scored.sort(key=lambda item: (-item[0], item[1]))
    best_total, _, best = scored[0]
    print(f"best draft: {best_total}/150 - {best['line']}")

    # The revision keeps the winner's words and only joins its two beats.
    assert REVISED_WINNER.replace(" \u2014 ", ". ") == best["line"], "revision must keep the winner's words"
    assert 1 <= len(REVISED_WINNER) <= CEILING, "revised line outside the 1-200 gate"
    assert "\n" not in REVISED_WINNER, "revised line must be one line"

    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(REVISED_WINNER + "\n", encoding="utf-8")

    # Read it back and check it byte for byte against the fingerprint.
    written = DESTINATION.read_text(encoding="utf-8")
    assert written == REVISED_WINNER + "\n", "entry file does not match the winner"
    digest = sha256(written.encode("utf-8")).hexdigest()
    print(f"winner ({len(REVISED_WINNER)} chars): {REVISED_WINNER}")
    print(f"sha256: {digest}")
    print(f"drafts scored: {len(scored)}, winner total: {best_total}/150")


if __name__ == "__main__":
    main()
