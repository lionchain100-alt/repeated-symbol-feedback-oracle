# Repeated-symbol feedback, checked against an assignment oracle

This small Python teaching program separates exact-position matches from the remaining symbol inventory. It uses invented strings over `A` and `B`; it has no dictionary, live daily answers, network dependency or connection to a game's private implementation.

I maintain Riddle List. This original code and explanation were generated with AI assistance and checked locally before publication. The [Wordle rules and official starting point](https://riddlelist.com/games/wordle/) provide context for readers learning about feedback-based word games. This repository's four-symbol exercises are mathematical fixtures, not playable Wordle guesses or claims about its source code.

## Run

Save the accompanying `feedback.py`, then run `python feedback.py`. Python's standard library is enough. Three test methods compare 336 binary target/guess pairs of lengths two through four with an independently structured assignment oracle, check literal examples and per-symbol inventory, and reject unequal or empty input lengths.

The teaching alphabet is deliberately small. For length four it produces 16 possible targets and 16 guesses, so every one of the 256 ordered pairs is inspectable. No natural-language word list or supposedly representative player sample is included.

## Why the first pass matters

For target `ABBA` and guess `AAAA`, the result is `G..G`. Exact matches consume the first and last A. The two middle guesses cannot both receive a present-elsewhere mark just because A occurs somewhere in the target. A membership test answers a weaker question than a remaining-inventory test.

For target `ABBA` and guess `BAAA`, the result is `YY.G`. The exact A at the end is reserved before the remaining A and B are assigned. The last unmatched extra A receives a dot. `ABBA` against `BAAB` produces `YYYY`: every symbol is available, but none occupies its exact position.

## What the oracle does differently

The main implementation counts unreserved symbols and consumes those counts in guess order. The oracle instead enumerates injective assignments from unmatched guesses to equal-symbol unmatched target positions. It prefers the maximum number of matches, then earlier guess positions. This independently structured finite search makes it useful for detecting a count-consumption or green-reservation mistake.

Neither method validates English words, interprets accents or implements every publisher's rules. Input is treated as a Python sequence of code points. The lesson is narrow: define the matching contract, reserve exact matches, and test multiplicity rather than mere membership.

## Limits

The exhaustive result applies to the stated finite fixtures. It is not a benchmark, a proof about every alphabet or an audit of a commercial game. Green means exact position, Y means an available unmatched symbol elsewhere, and dot means no remaining allocation under that contract. Colours are only labels; a user interface should also expose those states as text.
