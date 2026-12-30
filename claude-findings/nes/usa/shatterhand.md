# Shatterhand (U)

Shatterhand (USA).nes

- MD5: d13e4a1106f24cb2fc8124e064ff9d2a
- SHA1: 8badca09da49523e95c6f635a551d515833468b7
- SHA256: fbdfaab40aedda270d7473be37566b59e68811d932740c105d84fa6b1a7f19e1

## Secrets

### Test mode: bosses and sound test

1. On the title screen press **A, A, A, A, B, B, B, B, A, B, A, B, A, B, A, B** on controller 1. Let go of each button before the next. After a mistake start again.
2. A menu TEST MODE opens. **Select** moves the marker, **Start** chooses:

| Line | What it does |
|---|---|
| BGM TEST | music: **A** and **B** change the number (0 to 16), **Select** plays it, **Start** goes back |
| SOUND TEST | the same for sound effects (0 to 64) |
| BOSS A to BOSS F | goes straight to that boss |
| EXIT | back to the title |

Confirmed: tried in the emulator. Of the bosses only BOSS B was tried.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F626, RESET $FDB6, IRQ $FB78.
Status: **from code; the title screen code was run in MesenCE.**

Pad routine: bank 7 $C3ED. New presses in $04/$05, held buttons in $06/$07 (controller 1/2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: TEST MODE

On the title screen (state 5, code $CD45), press on controller 1:

**A A A A B B B B A B A B A B A B**

The list is at $CDB1 and the check at $CD85. Press one button at a time and let go in between: the held buttons must match exactly, and any mistake starts the code over. The last press opens a menu headed **TEST MODE** (state $24, code $D4E4).

**Select** moves the pointer, **Start** chooses:

| Item | What it does |
|---|---|
| BGM TEST | A and B change the number (0-16), Select plays it, Start goes back |
| SOUND TEST | The same for sound effects (0-64) |
| BOSS A to BOSS F | Go straight to that boss ($55 = 08, 0C, 0D, 0E, 12, 11) |
| EXIT | Back to the title |

Shadow of the Ninja uses the same sixteen presses.

Seen in MesenCE: the menu opens as described. BOSS B goes straight to a boss room (`$55` = $0C). I did not try the other bosses.

### Leftover: more test screens

The ROM also holds the texts "BANK TEST" and "CHR TEST". The menu has no entry for them.

### Other checks

| Where | What |
|---|---|
| $CD53 | Start on the title |
| $D279 | Name entry for a high score |
| $FE8C | Start pauses |

### Reset

No reset counter and no reset trick found.
