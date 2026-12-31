# Garfield no Isshukan (J)

Garfield no Isshukan (Japan) (En).nes

- MD5: 58ae3379c06a85e47f1f8e347b086a19
- SHA1: 8ec3c42e0b788eb7f3e1b1d0e6b3495a6a92a05d
- SHA256: 682c6d255760c8379eb42345623e19da55e5bce39cdc06aded620cd12e3eeb5f

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $C063, RESET $C000, IRQ $8080.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 4 $A185. Buttons in `$3B`, `$3C`, `$3F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
