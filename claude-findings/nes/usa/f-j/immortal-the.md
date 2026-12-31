# Immortal, The (U)

Immortal, The (USA).nes

- MD5: 512f142b73390287dea7fa0044aeb490
- SHA1: 56a7b53ee6bea58f3acdb9770b5b400ad211ee3a
- SHA256: a4df055a748656aadf5813e708eba0d7a2e7fa94488bf8aec86049f7244e259d

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

There are no special passwords ("certificates") either. A button recorder of the developers is left in the game, but it cannot be switched on.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $F84D, RESET $F6D6.

Status: **from code, not yet run.**

Pad routine: bank 7 $F204, called through $F158.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

No sequence check and no hidden combination.

**Passwords** ("certificates") have no special words. $E961 only wants at least 4 characters and a matching checksum in
the first four. The rest is the saved game.

### Not reachable: button recorder

$F158 can also play back buttons from a list (`$FC`) or record them into one (`$FD`). Playback runs the demos, one per
level. Nothing in the game switches recording on, so it is a tool left behind by the programmers.

### Other checks

| Where | What it does |
|---|---|
| $E8DB | Title: a button skips or ends the demo, Start begins |
| $9D6C (bank 5) | Password keyboard |
| $8CBE, $9263 (bank 6) | A and B in the inventory |
| $976A (bank 6) | Select |

### Reset

No signature, no button check, no Reset counter.
