# Ski or Die (U)

Ski or Die (USA).nes

- MD5: eba43efe25e7807ae68f969dfb9608e5
- SHA1: cc55c516852e03e2c3fcbc938dfaa094172abf04
- SHA256: 37056575765065978ff36ebca758507e7a286400d41fb1c00ac8fed4925378e5

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $E43B, RESET $FFEA, IRQ $E48E.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E54B. Buttons in `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 4 $A030: `lda 00; cmp A105,y; bcc A04A; iny; iny; iny; sty 9E; lda A107,y`

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.
