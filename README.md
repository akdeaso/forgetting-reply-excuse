# Hosting My Root Canal

[![make.fun · u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/akdeaso/forgetting-reply-excuse/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/akdeaso/forgetting-reply-excuse/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)

The entry, in full:

> Sorry, I sent my reply to my dentist, so Dr. Patel now thinks "yes, Friday, I'll bring the wine" confirms my root canal, and somehow I'm hosting it.

One sentence, 148 characters, submitted to the make.fun bounty
[Funniest One-Line Excuse for Forgetting to Reply](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62),
whose gate allows 1-200 characters.

## How the excuse works

Most late-reply excuses confess to neglect: busy, asleep, phone died.
This one confesses to a delivery error. The reply existed, it was even
enthusiastic, it just landed in the wrong thread.

- **A forgivable accident.** Sending a message to the wrong person is
  something every reader has done, so the excuse earns sympathy before
  it earns the laugh.
- **A named victim with a deadline.** Dr. Patel is not an abstract
  contact; he has a Friday appointment and a root canal on the books,
  so the mix-up has a physical consequence still walking toward the
  speaker.
- **The quoted evidence.** "Yes, Friday, I'll bring the wine" is the
  exact mis-sent sentence, and it doubles as proof: read in the
  dentist's thread, it confirms the procedure and adds catering.
- **The turn.** A patient is supposed to endure a root canal, not host
  one. "Somehow I'm hosting it" flips the speaker from guest of the
  appointment to its organiser, wine included, in four words.

## Running it

Python 3, standard library only, no dependencies to install:

```bash
python3 main.py
```

That writes the line to `/output/entry.txt`. To send it somewhere
else, set `MAKEFUN_OUTPUT_DIR`:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/forgetting-reply-out python3 main.py
cat /tmp/forgetting-reply-out/entry.txt
```

## What the code does

`main.py` keeps the submitted line as a single constant, byte for byte
what lands in `entry.txt` apart from the trailing newline. Before
writing, it validates the line against the bounty gate: 1-200
characters, one single-spaced ASCII sentence. If validation fails it
prints each problem and exits non-zero without touching the output. A
passing line is staged in a temporary file in the destination
directory, flushed to disk, made world-readable, and renamed over
`entry.txt`, so the file is never visible half-written and repeated
runs produce identical bytes. An unset, empty, or whitespace-only
`MAKEFUN_OUTPUT_DIR` all fall back to `/output` instead of creating a
directory named after stray spaces.

## Verifying locally

After a run, the output should be exactly one line. These checks
confirm the file matches the gate without trusting the script's own
report:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/forgetting-reply-out python3 main.py
wc -l -w -c /tmp/forgetting-reply-out/entry.txt
# expected: 1 line, 28 words, 149 bytes (148 characters + newline)
cat /tmp/forgetting-reply-out/entry.txt
```

Running the script a second time against the same directory should
leave the file byte-identical, since the write is a rename of a fully
staged copy rather than an append.
