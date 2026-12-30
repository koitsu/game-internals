# Bomberman (U)

Bomberman (USA).nes

- MD5: 775f664b177e561b34615614d160dfb7
- SHA1: 1a38860f7583e4619dacd293e80d80e7bd4ee021
- SHA256: c36cba4fd0cb894bc3202f995d00bb62993d6ec92ca0e038512f542bd2c90157

## Secrets

### See where the exit and the power-up are

The brick that hides the exit and the brick that hides the power-up look cracked and have another colour. It stays that way in later stages, and in the passwords the game then gives you.

1. On the title screen choose CONTINUE.
2. Enter one of these passwords:

| Password | Stage | Your items |
|---|---|---|
| **BAHIMNJDJNMNMNMNJDJF** | 1 | as in a new game |
| **BOBAMNABONCPPCIHABON** | 1 | 10 bombs, fire range 5, speed, walk through walls, detonator, safe from flames |
| **BOHIDJFEKJGKEFOLFHAC** | 50 (the last) | the same items |

Confirmed: the first and the third password were tried in the emulator. The second was only checked with a copy of the game's password check.

### Other secrets

No secret button code was found.

## Technical details

Mapper 0, PRG 16K at $C000, CHR 8K. NMI $C01A, RESET $C000 (-> $C30C), IRQ $FFF9.

Status: **from code; two of the three passwords were run in MesenCE.** All three were checked against a Python copy of
the game's decoder (`tools/bomberman_pw.py`).

### Pad routine

`$C19D`/`$C1BF`, in NMI. Each pad is read twice and must agree, otherwise both count as 0.
Held buttons: `$12` (pad 1), `$13` (pad 2).
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no button code, but the password can turn on a hidden "reveal" mode

#### Reveal the exit and power-up

The map holds a brick as 2, a brick hiding the exit as 4 and a brick hiding the power-up as 5.
The routine that draws a new stage normally hides the difference:

```
CB1B  lda $94 / beq $CB24
CB1F  lda ($26),y / jmp $CB30      ; $94 != 0: draw the real map value
CB24  lda ($26),y
CB26  cmp #4 / beq ; cmp #5 / beq  ; $94 = 0: draw 4 and 5 ...
CB2E  lda #2                       ; ... as ordinary bricks
```

With `$94` non-zero the two special bricks are drawn as cracked bricks (tiles $70-$73 for the
exit, $74-$77 for the power-up, palette 1) instead of whole ones (tiles $68-$6B, palette 0).

The only direct write to `$94` in the game is `$C3D7`, which clears it for a new game. But
`$94` is also one of the 20 password fields (table `$E360`), so a password can set it. It stays
set for later stages, and passwords the game then gives you carry it on.

| Password | Stage | Items | Reveal |
|---|---|---|---|
| `BAHIMNJDJNMNMNMNJDJF` | 1 | as a new game | yes |
| `BOBAMNABONCPPCIHABON` | 1 | everything below | yes |
| `BOHIDJFEKJGKEFOLFHAC` | 50 (last) | everything below | yes |

Seen in MesenCE: the first and third passwords are accepted and set `$94` to 1. In stage 1 one brick is orange and cracked among
the grey ones.

"Everything" is 10 bombs, fire range 5, speed, wall pass, detonator, flame pass. Bomb pass
(`$78`) is not stored in passwords.

Use: title screen, choose CONTINUE, enter the letters.

#### Password format

Entry `$DA8E`, decode `$DB7A`, encode `$E2BD`. Letters A-P map to 0-15 through `$DFA0`
(display letters `$E388`). Field = (letter + 7 + previous letter) & 15.

| # | Addr | Meaning | # | Addr | Meaning |
|---|---|---|---|---|---|
| 0 | $67 | score | 10 | $74 | extra bombs (0-9) |
| 1 | $77 | detonator | 11 | $63 | score |
| 2 | $DD | stage, low 4 bits | 12 | $75 | speed |
| 3 | $61 | score | 13 | $62 | score |
| 4 | $99 | sum of 0-3 | 14 | $9B | sum of 10-13 |
| 5 | $66 | score | 15 | $65 | score |
| 6 | $DC | fire range | **16** | **$94** | **reveal flag** |
| 7 | $64 | score | 17 | $DE | stage, high 4 bits |
| 8 | $79 | flame pass | 18 | $76 | wall pass |
| 9 | $9A | sum of 5-8 | 19 | $95 | 2x(4+9+14) + 15+16+17+18 |

All sums are mod 16. There are no fixed "magic" passwords, and no check that the stage is 1-50.

### Other button checks

| Where | Buttons | Purpose |
|---|---|---|
| $C368 | any | title: wait for release |
| $C373 | Start / Select | title: start / move cursor |
| $C4AA | Start | leave game over |
| $C61A | Start | pause |
| $DACC, $DAEC | A, Up/Down/Left/Right | password entry |
| $CFA4 | both pads ORed | player movement, bombs |

### Reset

Clears $0000-$06FF except the high score at $01-$07, which is kept if `$08`=$93 and
`$09`/`$0A`=0. No press counter and no Reset trick.
