# Platoon (U) (PRG1)

Platoon (USA) (Rev 1).nes

- MD5: e6666ad7ed68c01ee056bfffdf0c026c
- SHA1: bc47f18347687bff27add6346534526fad1f13b0
- SHA256: 9ac5bad7b50b4ab5b8205d4289b9690d9465df657b2c5adf94d296978cc4209f

Platoon (USA).nes

- MD5: 7583b693880d2ec25eada6b915ad873b
- SHA1: 87aa1f26ef9ef534a9a655964c9f3297908e26a8
- SHA256: fe1acf418dc864a56f22e2ba9cd2394bc63717a5b396a64906022388e9f084f4

## Secrets

### Special names

1. Score enough points to enter your name.
2. Enter one of these and finish with the end mark. **Left** and **Right** change the letter, **B** enters it.

| Name | What you get |
|---|---|
| **KOMADA** | a music test |
| **SUZUKIKUN** | the ending |
| **HIROKUN** | the ending |

In the music test **Up** and **Down** choose, **B** plays, and only **Reset** leaves.

It is the same in both versions of the game.

Confirmed: tried in the emulator with one version. (The high score was set there by hand.) The other version has the same names in its code.

### Leftover

A viewer for figures of the developers is still in the game, but it cannot be reached.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $FC4B, RESET $FFF3, IRQ $FCBD.

Status: **from code; the three names were run in MesenCE.**

Pad routine: $D4F2. New presses `$F5` / `$F6`, held `$F7` / `$F8`.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: three special names on the high-score screen

Score enough to enter a name, then type one of these and finish with the end mark:

| Name | Result |
|---|---|
| **KOMADA** | a music test |
| **SUZUKIKUN** | the ending |
| **HIROKUN** | the ending |

Left and Right change the letter, B enters it.

In the music test, Up and Down choose and B plays: title, game over, jungle walk, 2nd title, tunnel system,
bunker, ending, 3D jungle, final stage. No button leaves it, so press Reset.

```
8222  compare the name in $20-$29 with $8258 "KOMADA    "    ; equal: $827F, the music test
8233  compare it with $8262 "SUZUKIKUN "                       ; equal: $8276
8244  compare it with $826C "HIROKUN   "                       ; equal: $8276
8276  lda #$00 / ldx #$80 / ldy #$00 / jmp $FCBE               ; bank 0 $8000 = the ending
```

Bank 0 $8000 starts tune 8, which the music test calls ENDING, and that bank holds the staff text.
The score is saved in the table as usual before the name is checked.

Seen in MesenCE: KOMADA opens a list headed MUSIC TEST. SUZUKIKUN and HIROKUN both play the ending pictures. An ordinary name (ABC) goes back to the
title. The high score was set by hand and the game sent straight to the name screen, instead of playing for it.

### Leftover: sprite viewer on controller 2 (cannot be reached)

$8A12 (in banks 1 and 2) is an endless loop that shows one figure. The D-pad of controller 2 moves it, A
changes it, B changes a second number from 0 to 6. Nothing jumps to it.

### Other checks

| Where | What |
|---|---|
| $8138 (bank 6) | title: Start |
| $8B2E, $80A8, $80BA, $805C, $8021 | Start pauses, in each stage |
| $9040, $9232 and others (bank 6) | Start skips story screens |

### Reset

No Reset counter.

### Version: PRG0

The three secret names are here too, at the same address (bank 1 $8258). The button code differs in one place only (bank 5 $9192, firing).
