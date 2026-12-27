# Rockman 6 - Shijou Saidai no Tatakai!! (J)

Rockman 6 - Shijou Saidai no Tatakai!! (Japan).nes

- MD5: d9a4eed8b3c13a6bd74b2e9d20385afb
- SHA1: a1457985695066da2e3748eabaeb86e1adf78311
- SHA256: d603894fa78e4d511c1b9dedf2f74a65221260edf78a4e97da37aed102293a70

## Secrets

No secret that you can use was found. STAGE SELECT is a line of the ordinary menu after game over. There is also a test menu of the makers inside the game, but nothing opens it.

The rest of the game was only checked by a script, and nothing was tried in the emulator.

## Technical details

Mapper 4, 32x16K PRG, no CHR ROM. NMI $C000, RESET $FF70, IRQ $C14C.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 31 $C723. Buttons in `$11`, `$42`, `$40`, `$05B1`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

The open points were read by hand later; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 29 $AB25: `lda 05B1; cmp #88; beq AB33; jsr CB28` (A + Up)

### Words in the program

These words were found as text: STAGE SELECT. They can be part of an ordinary menu; no button code that leads to them was found.

### Test menu that is never called

The same as in the American version: menu at bank 20 $A005, picture viewer $A064, colour editor $A2FA (it wants B on controller 2, `$43`). Nothing in the game calls them.
