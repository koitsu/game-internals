# Meitantei Holmes - M kara no Chousenjou (J)

Meitantei Holmes - M kara no Chousenjou (Japan).nes

- MD5: acb1f47ef37cd8d6998312d9124d3379
- SHA1: 3b100a55ea901447c7a00255b84b3dc896887191
- SHA256: 63d344f5dbd11669b0fc54b728a2a928f66b1a92a3cfe6370f8516de16664c2c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C326, RESET $C000, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C1DF. Buttons in `$02`, `$03`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
