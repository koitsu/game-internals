# Golf (J)

Golf (Japan) (En).nes

- MD5: a9c717fb3886c6fcd63f0d16751dc0f1
- SHA1: cf50b7e8faee51bcc174a9db6a908726a7c2ffe7
- SHA256: 206b121ffb753ce0d3df69088a054c8375c8303631266ac7d1306075d04d5b8a

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C0A6, RESET $C000, IRQ $C0C4.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: read bit by bit, A in `$2E`; there is no variable with all buttons. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
