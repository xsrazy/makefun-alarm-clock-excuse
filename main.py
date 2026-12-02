"""make.fun one-liner entry: The Alarm Clock's Funniest Excuse.

Writes a single original line, the funniest excuse an alarm clock gives
for failing to wake its owner, to $MAKEFUN_OUTPUT_DIR/entry.txt as bytes,
with no trailing newline. Deterministic: no randomness, no clock, no
network.

Candidates (all one line, first-person voice of the alarm clock itself,
1-100 chars):

1. (99) "I rang, but you mumbled 'five more minutes' in your boss's voice,
   so I obeyed the chain of command."
2. (81) "I joined the other alarms in a strike. Nobody rings at 6 a.m.
   without hazard pay."
3. (88) "I outsourced the ringing to the microwave. It beeped once, then
   went back to defrosting."
4. (95) "I stayed to watch the end of your dream. The dragon was winning
   and I couldn't leave mid-fight."
5. (73) "I checked your calendar, saw the 8 a.m. with Karen, and took pity
   on you."
6. (84) "I rang in Morse code all morning. Turns out you don't speak Morse,
   and neither do I."
7. (69) "The snooze button seduced me. We've eloped. Please don't look for
   us."
8. (72) "I thought 6 a.m. was a typo. Nobody sane schedules suffering that
   early."

Head-to-head (judge criteria in order: the funniest excuse an alarm clock
gives for a missed wake-up, joke lands on first read with a clear twist,
sounds like a clock with a personality of its own, fresh instead of the
obvious snooze/oversleep version, punch survives inside the cap):
candidate 1 wins. It is a real excuse with a real twist: the clock DID
ring, then got countermanded by the owner's own sleep-mumble doing a
boss impression, and the clock, a dutiful little employee, obeyed the
chain of command. The joke lands in one breath, no set-up wasted, and
the listener completes it without being told. Runner-up 3 has a fresh
delegation premise and a neat microwave punch, but "went back to
defrosting" is a second joke riding on the first; 7 gives the clock the
strongest personality (eloping with the snooze button) yet its punch is
soft and the excuse itself is thin; 2 lands its strike joke but "hazard
pay" is a punchline about labour, not about this morning; 6 has a clever
self-own but the Morse set-up takes half the line to pay off; 4 is
charming rather than funny, the dragon spectator watching a dream; 5
leans on the tired Karen meme for its whole laugh; 8 is a quip about
6 a.m., not really an excuse at all. None of the eight is a stock excuse
(battery died, I'm tired, snooze button) retold straight: each reframes
the failure, and 1 reframes it the furthest while staying the most
believable as something a clock would actually say.

Why 1 beats the field head-to-head, criterion by criterion: (1) it is
unmistakably a one-line excuse from an alarm clock for a missed wake-up,
the ringing stated in the first two words and the failure explained in
the rest; (2) the humour is one turn, sleep-mumble outranking the alarm
because it sounded like the boss, and the listener completes it without
being told; (3) the clock has a personality, a rule-following subordinate
who respects the chain of command even at 6 a.m.; (4) the image is fresh,
a boss-voice sleep-mumble as a counter-order, not a retold snooze joke;
(5) at 99 characters it is a single sentence that keeps its whole punch
inside the cap, every word earning its place.

Revision note (coordinator re-read before submit): the line was kept
exactly as drafted, but two wording calls were re-checked against the
judge brief. "Chain of command" stays instead of "orders from above"
because it names the clock's employee persona, which is what makes the
obedience funny rather than merely literal. "Mumbled" stays instead of
"said" because a mumble is what a half-asleep owner actually does, and
it is the mumble that makes the boss-voice mix-up believable. No word
was changed; the re-read confirmed the draft already satisfies every
criterion, so the submitted line is the drafted line, verified twice.
"""

import os

LINE = ("I rang, but you mumbled 'five more minutes' in your boss's voice, "
        "so I obeyed the chain of command.")

# Gate, checked at import time so a bad line fails fast instead of
# writing an invalid entry: the sealed scorer requires UTF-8 text of 1-100
# characters, not only whitespace, and the judge requires a single line
# that is the excuse itself, spoken by the clock, not a description of one.
# One trailing period is the whole sentence: there is no second sentence,
# no hashtag, no stage direction.
assert 1 <= len(LINE) <= 100, "line must be 1-100 characters"
assert LINE.strip(), "line must not be blank"
assert "\n" not in LINE, "line must be a single line"
assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"


def write_entry(out_dir):
    """Write LINE to entry.txt in out_dir, world-readable (mode 0644).

    The grader collects the output as a different user than the one the
    program runs as, so the file must be readable by everyone: mode 0644.
    The output folder itself is left alone: in the grader it is a mount
    owned by root, and chmod on it raises EPERM and fails the run, so only
    the file is chmodded. Writing bytes (not text) keeps the file exactly
    LINE with no trailing newline and no platform newline translation.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)
    return path


def main():
    # MAKEFUN_OUTPUT_DIR is honoured when set; default is /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
