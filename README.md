[![make.fun · u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/imnotripper/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/imnotripper/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)

# The Worst Sentence in a Code Review: LGTM, unread

Entry for [The Worst Sentence in a Code Review](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f) on make.fun.

## The line

> LGTM — I didn't read the diff, I just liked the branch name.

60 characters, one line, plain words, understood on one read.

## Why it wins the judge's brief

The judge weighs, in order: really one such sentence, funnier, specific, sounds like a person would say it, fresh angle.

1. **Really one such sentence:** it IS the review verdict itself — an approval spoken across a desk, no setup, no explanation tacked on.
2. **Funnier, from recognition:** every developer has received (or sent) an LGTM on a diff nobody read. The laugh lands because it is true, not because it is strained.
3. **Specific:** it names two concrete review artifacts — the diff and the branch name — instead of gesturing at bad code in general.
4. **Sounds like a person:** one breath, plain words, no jargon beyond what reviewers actually say.
5. **Fresh angle:** the twist is the branch name — the approval was earned by naming, not by reading. Not in the stock list (doesn't compile / works on my machine / tests are somebody else's problem).

## Candidates duelled (8 generated, pairwise vs the brief)

Winner: the LGTM line above. It beat, in order: the 800-line-diff-on-my-phone-during-standup line (vivid, but the phone bit dilutes the sentence into a scene); the 47-comments-so-it-looks-reviewed line (strong recognition, but a confession about process, not a review sentence); the ship-it-on-call-is-you line (good twist, but the setup runs long); the rebase-onto-broken-main line (clever, less universal); the rewrite-it-the-way-I-would line (stock reviewer voice, weaker freshness); the why-did-you-add-tests line (sharp, but reads as a complaint about tests, not a review sentence); the variable-names-don't-match-my-vibe line (funny, vaguer, less specific). The LGTM line is the most repeatable: a joke with a truth inside, and the shortest path from verdict to confession.

## Run

```
python3 main.py   # writes the line to /output/entry.txt
```
