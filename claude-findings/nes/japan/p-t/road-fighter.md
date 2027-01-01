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

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. In the emulator only the title was looked at.

Pad routine: the controllers are read at bank 0 $C490. Buttons in `$09`, `$05`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### LEVEL SELECT

The text is at bank 1 $C842. It belongs to the normal menu $C4E0-$C50B, where Select (new presses in `$05`) changes `$50`.

### Other button tests

- New presses are in `$05`, held buttons in `$07`. On the title Select changes the level and Start begins; in the race Start is the pause ($C4A9).
- In the race only Left, Right, A and B are used. Controller 2 is read, but nothing uses it.
- Reset keeps the high score if 16 marks at $07F0 are still right ($C01D).
