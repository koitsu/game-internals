# NES Open Tournament Golf (U)

NES Open Tournament Golf (USA).nes

- MD5: 470b2ca8693a3b96cbca32a189853fd8
- SHA1: 53b47f2b68c353afbc822baee0a9172eb16e38af
- SHA256: d32010cdef7e07a4b23201b92576c06499992ae55a2c048d4ff2396ad8b12575

## Secrets

### Change the wind with controller 2

It works only in **TRAINING**.

1. In the CLUB HOUSE choose **TRAINING**, then a course and a hole.
2. On the view from above, go to the box with the swings (**SLOW, NORMAL, FAST**). If the box with the clubs is open, press B on controller 1 first.
3. Press **A on controller 2** to turn the wind a little. 16 presses are a full turn.
4. Press **B on controller 2** to make the wind stronger by 1. After 9 comes 0.

The arrow and the number for the wind change at once.

Confirmed: tried in the emulator. In a normal round it does nothing.

The Japanese version, [Mario Open Golf](../../japan/k-o/mario-open-golf.md), has the same secret.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $D2BF, RESET $FFF3, IRQ $CD73.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. The names and passwords, if the game has any, were not read for special words.

Pad routine: bank 15 $D11B. `$14` held, `$16` repeated, `$18` new; controller 2 in `$15`, `$17`, `$19`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The wind

Bank 15 $D1A7 turns each press into a letter (ABSXUDLR for controller 1, absxudlr for controller 2) in a queue at `$0400`. The table of the swing box, bank 13 $892D, sends a to $89C2 (direction `$96` + $10) and b to $89CF (strength `$97` + 1, 0 after 9). The entry for u does nothing. Both routines want bit 7 of `$04F6`, which only the training sets (bank 15 $D9C3, called from bank 14 $BD23).

Seen in MesenCE (1 January 2027), TRAINING, `$96`/`$97`: 00/00, after A 10/00, after B 10/01, after three more B 10/04, after two A 30/04. In the box with the clubs nothing changed. Control, stroke play for two: `$04F6` = 0, and A, A, B, B on controller 2 left 50/09 as it was.
