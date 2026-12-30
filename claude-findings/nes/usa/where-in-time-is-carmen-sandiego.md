# Where in Time Is Carmen Sandiego (U)

Where in Time Is Carmen Sandiego (USA).nes

- MD5: d0f7fee309824576925fa00e62e134f1
- SHA1: 1743d073a303303ff3f9748bbc7652c12242f328
- SHA256: 88d3dd5688ab4176c0cc651d21ff702bd7e28051aed6a2e68c547c666e73e274

## Secrets

### Seven sounds

It only plays seven sounds, eleven times over. Nothing else changes.

1. In the building take the elevator to the **BASEMENT** and choose **CREDITS**.
2. On the page with the names of the makers hold **Right**, and keep holding it.
3. Press **A, A, A, B, A, Start, A, Select, A, Select, A, Start, A, B, A, A**. There is no time limit.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $E1A5, RESET $E000, IRQ $E3AB.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $E40E. `$14`; new `$0326`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: a sound sequence

On the credits page (basement), while Right is held (`$14` = 1, $B240), a list of 16 presses is checked (bank 0 $B244, table $B2AA):

**A, A, A, B, A, Start, A, Select, A, Select, A, Start, A, B, A, A**

Between the presses only Right may be held. After the last press the game plays seven sounds in turn, eleven times over ($B27B). Nothing else changes.

Seen in MesenCE (26 December 2026): on the credits page, with Right held and the 16 presses made, the sound loop ($B274 to $B29C) ran for about 154 frames. The sounds themselves were not listened to. Without Right the page only waits for a button.
