# Takahashi Meijin no Bouken-jima II (J)

Takahashi Meijin no Bouken-jima II (Japan).nes

- MD5: 5778aec4315ff84380deb4a4dd0e394e
- SHA1: 1ad426971885be52b5aaae9b0ee33c74fe93488e
- SHA256: 55fe19f82dba84b4227e7f898bd1b50cd42b1ad8c4d13b153cd2702a757d2e53

## Secrets

### Test menu

1. On the title screen press **Right, Left, Right, Left, A, B, A, B**. These must be the first buttons you press there. If you press a wrong one, press Reset and try again.
2. TEST MODE opens. **Up** and **Down** choose a line, **A** starts it. There are pictures, sounds, the ending, the staff list, a jump to any stage (WARP) and items.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E0CF, RESET $FFAE, IRQ $E163.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $E1C2. Buttons in `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: DEBUG, SCENE SELECT, TEST MODE. They can be part of an ordinary menu; no button code that leads to them was found.

### Secret: test menu

Bank 5 $9190 (called at $8A4E while `$D0` is less than 2) writes the first eight presses to `$0320` (counter `$DF`) and compares them with the table $879E `01 02 01 02 80 40 80 40`. If they are right, `$70` = $0B and `$71` = $0A: TEST MODE, bank 5 $B772-$B82D (OBJ, CHA, SOUND, ENDING, STAFF, WARP, ITEM and an eighth line).

To test: watch `$DF` = 8, then `$70` = $0B.

Seen in MesenCE (26 December 2026): the code opens ワールド セレクト モード (world select mode) with eight islands; `$DF` = 8, `$70` = $0B.
