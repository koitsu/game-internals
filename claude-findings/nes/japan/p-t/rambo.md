# Rambo (J)

Rambo (Japan).nes

- MD5: f9f3ac311d47f03c3c7682ccdfc1de47
- SHA1: a9be23bbbdb8d282ecca22d7cb2bfee9c6755b18
- SHA256: 7b24026b087d6da3989110e17c4e9700449e6b8cd1fcfcd22b2fcfcbb5c5af1e

## Secrets

### Free experience

1. While you play (not in the pause), press **Down** 100 times. Press nothing else in between.
2. You hear a sound and get 15 experience points. You can do it again.

Confirmed: tried in the emulator.

### Free medicine

1. While you play, roll the **d-pad** around through all four directions, again and again. Do not press A, B, Select or Start.
2. After 32 full turns (it may need a few more) you hear a sound and get one medicine. You can carry 9 at most. You can do it again.

Confirmed: tried in the emulator.

The American version has both secrets too. No special password was found.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $EE55, RESET $C000, IRQ $C000.

Status: **read in the code; both secrets were tried in MesenCE.** Every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $C252, controller 1 only, result in `$0133`.

### Secrets: counted d-pad presses

Correction: the buttons were found by hand. The controllers are read at bank 7 $C252 and $C280, the result is `$0133`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Both secrets are in the code at bank 7 $C2D7, which runs while you play and not in the pause:

- $C3B5-$C40C: `$0136` counts presses of Down (`cmp #64`). At 100: +15 to the experience `$010E`/`$010F`.
- $C40F-$C44A: `$0135` toggles one bit for each direction. Each time all four are set, one turn is counted. At 16: +1 medicine (`$0116`, at most 9).

The check for Start+Up (`$0133` = $18) at $C0CE does nothing.

To test: watch `$0136`, `$0135`, `$010E` and `$0116`.

Seen in MesenCE (26 December 2026): in the first scene 100 presses of Down raised `$010E` from 0 to $0F. The screen shows these points as ANGER (0015).

Seen in MesenCE (26 December 2026): after 20 turns `$0135` = $6A and there was no medicine, after 40 turns `$0116` = 1 and the screen showed x1. Each direction switches its bit on and, in the next turn, off again, so 16 counts need about 32 turns.

### Password

Bank 5 $8F58 is the page where you write the password. $9248 undoes the scrambling (exclusive-or with bytes of the program) and compares the sum with `$010A`. No fixed word is compared.

### The American version

All 74 uses of `$0133`, `$0135` and `$0136` are the same as in [Rambo (U)](../../usa/p-t/rambo.md).
