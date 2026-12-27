# Astro Robo Sasa (J)

Astro Robo Sasa (Japan).nes

- MD5: ac46e8b414b8b7864bc7f5a57deaba00
- SHA1: 85993a1febccbde24468f8bc741e99955de76834
- SHA256: 90286c3bed688eb88ce98356e7e9da7115026d4cfc26abe4984bdc5e036e27c8

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $FE54, RESET $FF64, IRQ $FF49.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $D7D0. Buttons in `$13`, `$14`, `$05`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
