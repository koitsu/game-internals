# Puyo Puyo (J)

Puyo Puyo (Japan).nes

- MD5: 0a2b4e9e85541b0eb09041bb1a0b8d65
- SHA1: b88ed1c09a97afaa26307888a2b815b3eb6ee69e
- SHA256: 5511d54d15e54582520b1509006c93d162992118b28731eae7acad9eac0ccbbd

## Secrets

### Empty field

On the options page with 1PLAYER chosen, hold **A + B + Up** and press **Start**. The game opens with an empty field in which nothing falls. **Start** goes back to the options. It looks like a leftover of the makers; no use for it was found.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $E929, RESET $E000, IRQ $E97D.

Status: **read in the code; tried in MesenCE.**

Pad routine: the controllers are read at bank 7 $E1F5. Buttons in `$24`, `$25`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 6 $8152: `$26` with the bits $D8 and `$6F` & 3 = 0 go to $8160.
- Leftover, bank 7 $E080: A + B + Select + Start + Up held at Reset copies the byte at $FF08 to `$01`. That byte is 0, so nothing happens; another value would change the colours ($D0CE).

The disk version (Famimaga Disk Vol. 5) has the same empty field.

### Test notes

$8160 ran and the field stayed empty.
