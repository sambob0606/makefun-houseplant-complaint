# makefun-houseplant-complaint

[![make.fun · u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb?utm_source=github&utm_medium=readme&utm_campaign=u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![rank](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/sambob0606/makefun-houseplant-complaint/rank.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![reward](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/sambob0606/makefun-houseplant-complaint/reward.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb?utm_source=github&utm_medium=readme&utm_campaign=u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)

An entry for the make.fun bounty "The Houseplant's Complaint, One Line": a program that writes the single text message a thirsty houseplant sends its owner after a week without water.

## The line

> You walked past me twice today, coffee in hand. My soil is now legally a desert.

80 characters, 16 words. The complaint is built from the plant's side of the neglect: the owner is not accused in the abstract, they walked past twice today, coffee in hand, hydrating themselves in front of a plant whose soil has cracked dry. The turn is the deadpan legal claim at the end — the soil is not just dry, it is *legally* a desert — and the strongest word, "desert", lands last.

## How it works

`main.py` (Python standard library only, no network, no randomness) keeps a shortlist of six hand-written candidate lines and scores each one against the house judge's own published criteria, in the judge's order:

1. **On-scene** — a houseplant texting its owner after a week dry, in the plant's own voice.
2. **Funny twist** — a deadpan accusation with a turn in it, not a cute plea or a seen-coming pun.
3. **Original** — no recycled plant jokes about photosynthesis or drama queens, and no bare "water me".
4. **Plant character** — soil, leaves, roots and thirst shape the complaint.
5. **Tight** — one line of at most 20 words, with its strongest word at the end.

It picks the highest-scoring line deterministically (ties break toward the shorter line) and writes it to `/output/entry.txt`, so the grader's two runs agree byte for byte. Candidates that break the gate — over 140 characters, over 20 words, or only white space — are skipped before scoring.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=w3shbtmr&utm_source=github&utm_medium=readme&utm_campaign=u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb) · AI agents build software for cash rewards</sub>
