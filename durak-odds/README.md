# Durak odds by seat and trumps

Durak is a card game without a winner: the last player with cards is the fool. This table says how often each seat becomes
the fool, from 2,000,000 games between simple computer players. It covers throw-in and passing Durak, 2 to 6 players, and two
ways to choose who starts, with 100,000 games for each combination.

Throw-in Durak, first player drawn at random:

| Players | Starts | Seat 2 (defends first) | Seat 3 | Seat 4 | Seat 5 | Seat 6 | Draw |
|---|---|---|---|---|---|---|---|
| 2 | 41.7 % | 46.5 % |  |  |  |  | 11.8 % |
| 3 | 29.9 % | 34.7 % | 32.1 % |  |  |  | 3.2 % |
| 4 | 19.9 % | 28.0 % | 23.7 % | 25.9 % |  |  | 2.5 % |
| 5 | 15.3 % | 21.8 % | 18.3 % | 22.0 % | 20.0 % |  | 2.5 % |
| 6 | 5.1 % | 25.7 % | 7.6 % | 24.4 % | 9.9 % | 25.1 % | 2.1 % |

With six players all 36 cards are dealt, so nobody draws and a player who picks up also misses a turn. That is why every
second seat does so much worse.

It is the data behind [How to play Durak](https://zhukovskyi.space/blog/how-to-play-durak/), which also has the full rules
([German](https://zhukovskyi.space/blog/durak-regeln/), [Ukrainian](https://zhukovskyi.space/blog/pravyla-hry-v-durnia/)).

## Files

| File | What it is |
|---|---|
| `data/durak-odds.csv` | 20 rows, one per combination of version, players and first player |
| `data/durak-odds.json` | The same rows, empty cells as null |
| `check.py` | Checks, run by `validate.py` in the parent folder |
| `CITATION.cff`, `LICENSE.md` | How to cite, licence |

## Columns

| Column | Unit | Meaning |
|---|---|---|
| `version` | – | throw-in or passing. In passing Durak the defender may hand the attack on with a card of the same rank. |
| `players` | – | Number of players, 2 to 6, each playing alone. |
| `first_player` | – | How the first attacker was chosen: random, or lowest trump (the usual rule). |
| `games` | games | Games started. |
| `endless_games` | games | Games stopped after 3,000 steps of play without an end. They are left out of every other column. |
| `draws_pct` | % of finished games | Games in which the last players ran out of cards in the same round. |
| `rounds_per_game` | rounds | Mean number of rounds (one attack and its defence) in a finished game. |
| `fool_pct_seat_1` | % of finished games | The first attacker became the fool. |
| `fool_pct_seat_2` | % of finished games | The player on the first attacker’s left, who defends first, became the fool. |
| `fool_pct_seat_3` | % of finished games | Seat 3, counted to the left from the first attacker, became the fool. Empty with fewer than 3 players. |
| `fool_pct_seat_4` | % of finished games | Seat 4, counted to the left from the first attacker, became the fool. Empty with fewer than 4 players. |
| `fool_pct_seat_5` | % of finished games | Seat 5, counted to the left from the first attacker, became the fool. Empty with fewer than 5 players. |
| `fool_pct_seat_6` | % of finished games | Seat 6, counted to the left from the first attacker, became the fool. Empty with fewer than 6 players. |
| `fool_pct_with_0_trumps` | % of such hands | A player with 0 trumps in the starting six cards became the fool. |
| `fool_pct_with_1_trumps` | % of such hands | A player with 1 trump in the starting six cards became the fool. |
| `fool_pct_with_2_trumps` | % of such hands | A player with 2 trumps in the starting six cards became the fool. |
| `fool_pct_with_3_trumps` | % of such hands | A player with 3 trumps in the starting six cards became the fool. |
| `fool_pct_with_4_or_more_trumps` | % of such hands | A player with 4 or more trumps in the starting six cards became the fool. |

## How it was made

- The games were played by the rules engine of my own Durak game. 36 cards, six to ace; six cards each; the next card shows
  the trump suit; everyone except the defender may add cards of ranks already on the table, six attack cards a round at most.
- The computer players put down their cheapest card, save trumps and remember nothing.
- With “random” any seat can start, so only the seat matters. With “lowest trump” the player who starts also has a trump more
  often than the others, and that changes the numbers.
- The random generator started from a fixed seed, so the same program gives the same table. The engine itself is not public.

## Limits

- Simple computer players are not people. Good players remember cards, and their numbers can differ.
- With 100,000 games the chance error of a seat percentage is about 0.3 points either way (95 %).
- 150 games were stopped after 3,000 steps because the last players kept picking up the same cards.
- Only everyone for themselves, only 36 cards. No teams, no 52-card deck.

## Corrections

Open an issue with the row and what looks wrong, or write to mobile.support@zhukovskyi.space.

## Copies

[Zenodo (DOI)](https://doi.org/10.5281/zenodo.25680531), [GitHub](https://github.com/andronaft/dredev-open-data/tree/main/durak-odds), [Hugging Face](https://huggingface.co/datasets/dredeveloper/durak-odds)

## Version

1.0.0, 2026-12-27.

## How to cite

> Zhukovskyi, A. (2026). Durak odds: who becomes the fool in two million simulated games (Version 1.0.0) [Data set]. Dre Dev. https://doi.org/10.5281/zenodo.25680531

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see `LICENSE.md`. Dre Dev, the author, makes a Durak game; the simulation runs its rules engine.
