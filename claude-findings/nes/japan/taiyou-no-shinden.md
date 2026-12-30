# Taiyou no Shinden (J)

Taiyou no Shinden (Japan).nes

- MD5: 5d5d51c53f8a2d39acc9fc9e59533619
- SHA1: 19a3d849a54f3ef3844832ede7b639f86159106f
- SHA256: 75777ae2d8a47465be209d2675d0a253d51a30fe5a0742b449b3360a76427112

## Secrets

### Sound test

1. Hold **A** and **B** together, and no other button.
2. Switch the game on or press Reset, and keep holding until SOUND TEST appears.
3. **Right** and **Left** change the number, **Down** plays, **Up** stops. Press Reset to leave.

Confirmed: tried in the emulator.

### Play with the last picture

After the ending the picture of a man and a woman with green hair stays on the screen, with a KEY WORD under it. **Left, Up, Down, Right** and **Select** each change their eyes or mouths.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C003, RESET $C000, IRQ $C006.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 15 $C888. Buttons in `$00`, `$05F4`, `$04`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 1 $82B1: `lda 00,x; ldy D2DE,x; cmp CA00,x; ldy 00D7,x`

### Words in the program

These words were found as text: SOUND TEST. They can be part of an ordinary menu; no button code that leads to them was found.

### Secret: sound test

Bank 4 $801E looks once, at the start of the title, whether `$00` = 3 (A+B). Then it goes to $8C91. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80. Up sends $15 (stop).

### Last screen

Bank 4 $8F7B: each button changes a part of the picture. If all four directions are pressed at once (`$00` = $F0, not possible on a normal d-pad), message $0E is shown ($8F86).

To test: watch `$05E9` and `$05FF`.

Seen in MesenCE (26 December 2026): SOUND TEST 00 opened. `$05E9` was 0 when read.

Seen in MesenCE (26 December 2026): the ending was started by hand (the jump at $8027 was changed to $8EC1 in the emulator, then A + B at power-on). The last picture came after 11,400 frames. Each of the five buttons changed the eyes or the mouth of one of the two; without buttons the picture stayed the same.
