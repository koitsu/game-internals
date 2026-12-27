# Road Fighter (J)

Road Fighter (Japan).nes

- MD5: 278942ecd4606fde731e85e93e8e8edd
- SHA1: 0b345debb4e18f4434ef5c20c7a513135366fba3
- SHA256: 6b366c269830dd1c72a5e7d2526f8ce60e55cfc477cdb0c360778af00f8186ff

## Secrets

No secret was found. LEVEL SELECT is the ordinary menu that comes after you press Start. Select changes the level there.

The rest of the game was only checked by a script, and nothing was tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C068, RESET $C010, IRQ $C0F4.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 0 $C490. Buttons in `$09`, `$05`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

The open points were read by hand later; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: LEVEL SELECT. They can be part of an ordinary menu; no button code that leads to them was found.

### LEVEL SELECT

The text is at bank 1 $C842. It belongs to the normal menu $C4E0-$C50B, where Select (new presses in `$05`) changes `$50`.
