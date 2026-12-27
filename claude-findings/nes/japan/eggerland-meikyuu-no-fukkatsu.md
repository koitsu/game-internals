# Eggerland - Meikyuu no Fukkatsu (J)

Eggerland - Meikyuu no Fukkatsu (Japan).nes

- MD5: 4f5c22fb49342b989203f73a338acfca
- SHA1: 7df0fe12f53fd82a7d3244678106ce8014658d84
- SHA256: f2808603aaefdc8ef1c619b8f42487f8eb2e1f4807fd11e7155d5e9865bda7ce

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $EF7C, RESET $C000, IRQ $C079.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $EF54. `$0A`/`$0B` new, `$08`/`$09` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

The game has passwords. The only checks are normal menu and play buttons (title at bank 3 $83B3).
