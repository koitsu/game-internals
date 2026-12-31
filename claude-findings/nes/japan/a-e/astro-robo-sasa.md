# Astro Robo Sasa (J)

Astro Robo Sasa (Japan).nes

- MD5: ac46e8b414b8b7864bc7f5a57deaba00
- SHA1: 85993a1febccbde24468f8bc741e99955de76834
- SHA256: 90286c3bed688eb88ce98356e7e9da7115026d4cfc26abe4984bdc5e036e27c8

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $FE54, RESET $FF64, IRQ $FF49.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: $D7C5 returns the held buttons in A and `$05`. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
