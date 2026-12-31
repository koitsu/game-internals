# Moe Pro! '90 - Kandou Hen (J)

Moe Pro! '90 - Kandou Hen (Japan).nes

- MD5: 7e97cbbce696d20b2e3c0fbd68004d47
- SHA1: 76b2c679a6e0a67650fcd767b6a1e482d0cbe4fe
- SHA256: 27679be64180abf00914964341fd7857e4eb9ec0145e938424579b0ce5dd9a77

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 18, 16x16K PRG, 16x8K CHR. NMI $C120, RESET $FE00, IRQ $C1CD.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C9A7. Buttons in `$31`, `$35`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
