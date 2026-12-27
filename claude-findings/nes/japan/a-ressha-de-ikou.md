# A Ressha de Ikou (J)

A Ressha de Ikou (Japan).nes

- MD5: 5b70f779440a4606cea0ec3a19638fab
- SHA1: a77fda649dc8a8bcee4f9c896cda7dfb4359a72a
- SHA256: 9053e6359e87bf1f9e7e8aee8ebbfd13414d359113dacec335552915bb8ad118

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 8x16K PRG, 2x8K CHR. NMI $0100, RESET $CB22, IRQ $E6BE.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $CE8B. `$80` (pad 1) / `$81` (pad 2, never used).
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses. Every test is for one button, or for any button at all.

### Reset

No reset trick.
