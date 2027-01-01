# Youkai Douchuuki (J)

Youkai Douchuuki (Japan).nes

- MD5: fb04ee1c3208e17d7db6378de921c4f6
- SHA1: b694f6039fe31f3096751044e2b7c955e39fc9bf
- SHA256: 23458a9f3389b0b79bc8023103795f126e478302ce445f89b9694e01e8c15951

## Secrets

### Test menu

1. Hold **A, B and Up** together on **controller 2**, and no other button there.
2. Switch the game on or press Reset, and keep holding until TEST MODE appears.
3. **Up** and **Down** choose a line (pictures, music, sound effects), **Left** and **Right** change the number, **A** plays, **B** stops. Press Reset to leave.

Confirmed: tried in the emulator.

### Another title

1. Hold **Select** on controller 1.
2. Switch the game on or press Reset, and keep holding until the title appears.

The title now reads 妖艶道中記 instead of 妖怪道中記: "the bewitching" instead of "the ghosts'" travel diary. Nothing else was seen to change.

Confirmed: tried in the emulator.

### A guest at the inn

1. Go to an inn that asks for 5000 a night (ひとばん5000ですが とまりますか?) and stay there.
2. While Tarosuke sleeps, press **A 20 times** as fast as you can, before he wakes up. Press no other button together with A.

A woman appears, lying next to him. By the code this works only in the last three of the five stages.

Confirmed for the third stage: tried in the emulator, with the inn and the stage set by hand. Without the presses he sleeps alone. The other two stages come from reading the code; in the last one the text and the money also change there, which was not tried.

### The cook in hell

1. Get the worst ending: Tarosuke falls into hell and is boiled in a pot.
2. While the text is being written, press **B 20 times**.

After the text the demon no longer stirs the pot. He shakes seasoning into it.

Confirmed: tried in the emulator, with the ending started by hand. Without the presses he stirs.

SCENE SELECT MODE is the second line of the ordinary continue menu, not a secret.

## Technical details

Mapper 19, 8x16K PRG, 16x8K CHR. NMI $E0A5, RESET $E010, IRQ $E170.

Status: **read in the code; confirmed in MesenCE, the inn and the ending with the place set by hand.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $E215. `$65` / `$66` = new buttons of controller 1 / 2, `$67` / `$68` = held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Places with more than one button

- bank 0 $8C34: `bit 8D; cmp (07),y; lda #25; sta 07D2; lda D0; clc; adc #2B; sta 07D3`
- bank 7 $E937: `lda B6; cmp #20; bne E946; inc D2; lda #00; sta B6; sta 03E2; lda #00`
- bank 7 $E9DC: `lda B6; cmp #20; bne E9E8; inc D2; lda #00; sta B6; lda 83; clc`

### Words in the program

These words were found as text: SCENE SELECT, TEST MODE. They can be part of an ordinary menu; no button code that leads to them was found.

### Test menu

The button variables are written at bank 7 $E236. `$8D`/`$8E` are values of the movement scripts, not buttons.

The first step of the title (bank 0 $8886) looks once at controller 2: `lda 68; cmp #C8` (A+B+Up). Then `$70` = $0C and `$71` = 8: TEST MODE (start bank 0 $9970, controls $9A19; text bank 6 $A4AC: OBJ, BGM, EFFECT and colours).

The same step looks for Select held on controller 1 ($88CD) and then puts $3C into `$07D1` (a graphics bank, normally $21): the other title.

### The inn and the ending

Half of bank 5 runs at $C000: add $2000 to the addresses here.

- Inn, bank 5 $AE50 (scene `$F9` = 8, step `$0101` = 2): each `$65` = exactly $80 adds 1 to `$0103`. At $14 an object from the table at $AEC4 (`00 00 27 28 29`, by the stage `$D0`) is made. For `$D0` = 4 also `$FA` = $23, `$048D` = $7F, `$0480` = 7. The time is over when `$06AF` reaches $0E.
- Ending, bank 5 $BE20: each `$65` = exactly $40 adds 1 to `$0103`. From $14 on, if `$F9` = $15 (the ending in hell), `$07E2` = $62, otherwise $73.

SCENE SELECT MODE is a line of the continue menu (bank 0 $9514-$955A, marker `$0622` = $8A or $9A).

To test: watch `$70` = $0C and `$71` = 8.

Seen in MesenCE (26 December 2026): TEST MODE with OBJ, BGM and EFFECT opened; `$70` = $0C.

Seen in MesenCE (31 December 2026): Select held at the start: `$07D1` = $3C and the other title; without it $21.
- Inn: `$D0` = 2, `$03DC` = 90, `$F9` = 8, `$A2` = 2, `$A3` = 5, `$71` = 0, `$70` = 4 by hand. 40 presses of A: `$0103` = $80 and the woman. No presses: only the hero. 24 slower presses: only 15 were counted, nothing came.
- Ending: `$DC` = 0, `$71` = 0, `$70` = 5 by hand. With the presses of B `$07E2` = $62 and the seasoning; without them $73 and the stirring.
