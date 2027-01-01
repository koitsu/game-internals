# Jackal (U)

Jackal (USA).nes

- MD5: 7c54d27e8b5a100ef8e6429e6c81959b
- SHA1: c0067eb00e9f1f82561e9a96a5c2b7e22cee806c
- SHA256: cef0fe040f4149f2aeddc5706b5d032e5769a55e27cf3fa696e808ff3496598e

## Secrets

### Take a life from the other player

1. In a game for two players, when you have no lives left, hold exactly **A + B**.
2. You come back next to the other player with one of their lives.

It does not work if the other player has only their last one. You can do it again each time you run out.

Confirmed: tried in the emulator. (The lives were set to 0 there by hand.)

No other code was found.

## Technical details

Mapper 2, 8x16K PRG, CHR RAM. NMI $C292, RESET $C23D.

Status: **from code; taking a life was run in MesenCE.**

Pad routine: $C96A. `$F1`/`$F2` held, `$F5`/`$F6` new.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: take a life from the other player

**In a two-player game, when you have no lives left, hold exactly A+B.**

$E8BA checks this for a player whose life counter (`$31` or `$32`) is 0. If the other player's counter is 2 or more, one
life moves over to you and you come back at the other player's position ($E8D4-$E8EC). If it is 1 or 0, nothing happens.

It works again each time you run out.

Seen in MesenCE, with the life counter set to 0 by hand: A+B takes one life (0 becomes 1, the other player goes from 5 to 4). When the other
player has only 1, nothing happens.

No other code was found: there is no sequence check anywhere.

### Other checks

| Where | What it does |
|---|---|
| $C852, $C9B6 | Title: Select chooses, Start begins |
| $DE42 | Start pauses |
| $E8FB | B fires; holding it repeats |
| $E934 | A fires the other weapon |

### Reset

RESET keeps the high score page if the signature in `$07F0`-`$07FF` is right. No button check, no Reset counter.

### Compared with the Japanese version

[Final Command - Akai Yousai](../../japan/f-j/final-command-akai-yousai-fds.md) is the same game on disk.

| | Japan | USA |
|---|---|---|
| Take a life with A + B | yes, file 6 $BCB1 | yes, bank 7 $E8BA |
| Continue, three times | secret: hold A + B + Start at GAME OVER | open: the page CONTINUE, YES or NO |
| One player with two controllers | 2 PLAYERS B on the title screen, where the life trick does not work | not there |

The continue here: bank 7 $C6CF, if `$34` is less than 3, `$18` = 8, the page CONTINUE. $C852: Start on YES raises `$34` and loads the same stage.

Seen in MesenCE (31 December 2026), `$18` = 6 and `$19` = 0 set by hand: the page CONTINUE came without any button; Start on YES: `$34` = 1, `$31` = 5 and the same stage. Without a button the page stayed.
