# The Adventures of Bayou Billy (U)

Adventures of Bayou Billy, The (USA).nes

- MD5: 0d2b6d1a40e4ef6b365b305672804e16
- SHA1: 7e5f2804b3782a45bbda6c0a1b820aef598049d8
- SHA256: 3ea11f1d4df0ed63aabec579c01b5e9cb12cfe7c3b40028cab317cbf23567ca5

## Secrets

No secret button code was found. Two small extras come when you finish the game. No code is needed for them.

### Hear the music of the ending

1. Finish the game. Do not press Reset or switch off.
2. In the title menu open the sound mode (fourth line).
3. Keep pressing **Up**, past two empty lines, until you reach ENDING.

Confirmed: tried in the emulator. (Finishing the game was imitated there.)

### Skip the ending

1. Finish the game a second time. Now **A** skips the ending. The first time it does nothing.

Confirmed: tried in the emulator. (The ending was started there by hand.)

## Technical details

Mapper 1 (MMC1), PRG 8x16K. Fixed bank 7 at $C000. NMI $DC1A, RESET $FFF2 -> $DBBB, IRQ $DCD2.

Status: **from code; both extras were run in MesenCE.**

Pad routine $E43B/$E47F (bank 7): both pads are ORed together, so either pad works everywhere.
Held `$F1`, new `$F5`. Zapper trigger from $4017 bit 4: `$F3` pulses on release.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no joypad or Reset secret found

There is no button buffer or sequence table, and no code compares buttons against a list.
A search of the whole ROM for the usual Up Up Down Down Left Right Left Right bytes, in both
bit orders, found nothing.

#### Every reader of the buttons

| Where | Buttons | Use |
|---|---|---|
| $E4AD | Start, Select, Up, Down | title and its four-item menu (`$2A` = 0-3) |
| bank 6 $A3BC | A, B, Start, Up, Down | sound mode (menu item 4): stop, play, exit, next, previous |
| bank 6 $A617 | Start, Select | leave the demo |
| $EC19 | Start, Select, Up, Down, A/B | practice menu: choose, or A/B to go back |
| $E9C2 | A, B | skip part of a scene |
| $EA4C | Start | skip a wait |
| $EAEA, bank 1 $BC12, bank 5 $9F8F | A | skip story scenes |
| $ED67 | Start | pause |
| bank 4 $A2F1 | A | skip the ending, see below |
| bank 4 $A5B4 | Start, Select | leave the final screen |
| bank 3 $812E, $87B5-$8807, $B3E8 | A, B, directions | fighting stages |
| bank 4 $9CBD-$9D08 | A, B, directions | shooting stages with a pad |
| bank 5 $9AD1-$9D99 | A, B, directions | driving stages |

### Small extras unlocked by finishing the game

Neither needs a code.

- **ENDING in the sound mode.** The ending sets `$07F0` ($A324, bank 4). Without it the sound list
  stops at a marker ($A40A, bank 6). With it you can keep pressing Up past two blank entries to
  reach ENDING, sound `$86`. Power-off or Reset clears it.
  Seen in MesenCE with `$07F0` = 1 set by hand: ENDING is in the list. Without it the list stops at BOSS OUT.
- **Skipping the ending.** From the second loop on (`$3A` non-zero), A skips the ending
  ($A2ED, bank 4). The first time, A does nothing there.
  Seen in MesenCE with the ending started by hand: with `$3A` = 1, A ends it at once and the game goes on; with `$3A` = 0 it plays on.

### Reset

$DBBB clears all of $0000-$07FF. Nothing survives, so Reset presses cannot be counted, and no
button is read during startup.

### Not covered

Gameplay secrets, including the bonus for completing the practice stages (`$07BB`).
