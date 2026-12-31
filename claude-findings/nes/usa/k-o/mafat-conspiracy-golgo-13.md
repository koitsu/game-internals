# Mafat Conspiracy - Golgo 13 (U)

Mafat Conspiracy, The (USA).nes

- MD5: cca54772cdea48a7d01ac951e99f53a2
- SHA1: ca876534254328fd1082d31bd90be523fb84ce1e
- SHA256: 7381624f5a5cdb3486fde69ab08e01ed0b47cc79a4d8ec8e176b494d0cdca071

## Secrets

No secret button code that works was found.

A scene select, a cutscene viewer and a sound test of the developers are still in the game, but no button opens them. The scene select appeared in the emulator only after the game's memory was changed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E5E1, RESET $E040, IRQ $E3F8.

Status: **from code; the scene select was run in MesenCE.**

Pad routine: $D9BA. `$06` / `$07` held, `$08` / `$09` new.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no working secret codes found

There are three developer menus in the ROM, but I found nothing in the finished game that opens them.

### Leftover: scene select, cutscene viewer and sound test

The game always runs in one of ten modes (`$74`, table at $E176). Modes 5, 8 and 9 are test menus:

| Mode | Code | What it does |
|---|---|---|
| 5 | bank 3 $B7ED | scene select. Up / Down choose the scene, A starts it, B opens mode 9. **Controller 2** changes two more values: Left / Right `$7E` (1 to 27, sent to the sound code) and Up / Down `$7D` (1 to 19) |
| 8 | $E18B | cutscene viewer. Up / Down choose number 00 to 28 (hexadecimal), A plays it |
| 9 | $E218 | sound test. Up / Down and Left / Right choose, A plays |

Mode 8 is on the list of mode 5, and mode 9 is reached with B in mode 5. So everything hangs on mode 5, and nothing sets it.
I checked each place that writes `$74`, and the tables behind them: maze exits (bank 0 $8B60 and $8441), stage records (bank 6 $A827),
cutscene scripts (command $0D, bank 2 $9086) and the fixed values. None holds a 5.

To see the menu in an emulator, set RAM `$74` to 5 and `$75` to 0.

Seen in MesenCE that way: a page headed STAGE SELECT with a list (VISUAL, PA 1, PA 2, ...). PA 3 starts stage 1-3. Controller 2 changes `$7E` and `$7D`
by one, and B sets mode 9. The pages of modes 8 and 9 were not seen.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| bank 2 $8B45 | Select, Start | skip a cutscene, start or continue |
| $E142 | Start | pause |
| bank 0 $819F, $8355 | A, D-pad | maze |
| $C189 to $C46B, bank 4 $B3C6 to $BBE3 | A, B, D-pad | play |

The game has no passwords.

### Reset

RAM is cleared and no button is read.
