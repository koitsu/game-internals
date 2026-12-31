# Olympus no Tatakai (J)

Olympus no Tatakai (Japan).nes

- MD5: ec5c39fe7719382d8abdbefd64278f76
- SHA1: 9eabc38973349d48f3d512259c44d0a65ad7b313
- SHA256: 3927ab867c14ff50219fb457cffcfedea4b80a6e92827ff94a49202586986c06

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $D42F, RESET $FFDA, IRQ $FFDA.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: bank 7 $D7C2. Buttons: `$F8` new, `$F9` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The uses are ordinary: walking, menus, text, names and the password. `$5D` holds the direction of a movement, not buttons; the list at $F5B1 chooses the music for a room.

The [American version](../../usa/a-e/battle-of-olympus.md) has no button code either.
