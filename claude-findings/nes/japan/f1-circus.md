# F1 Circus (J)

F1 Circus (Japan).nes

- MD5: ad3c7a93e5409e187c64299fbdb4dbf9
- SHA1: 76ca8c96a1f7f1be7b1cc563b3186f6643967e12
- SHA256: 324f88107b3ff9bb04c9e8afdfc565afaac0ce34a3250920f706f619db33098f

## Secrets

No secret was found. SOUND SELECT is an ordinary line in the game's option menu.

Only the question about these words was read by hand; the rest of the game was only checked by a script.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $C194, RESET $FFD8, IRQ $C262.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 15 $FCCE. Buttons in `$F5`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### The words SOUND SELECT

They are in the screen data at bank 8 $AD36 to $ADB0, together with the choices BGM / SE. The options screen at $ACBB draws them. No button code is involved.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SOUND SELECT. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
