# Tatakai no Banka (J)

Tatakai no Banka (Japan).nes

- MD5: 7209605195bb0550fdf4bd76caee8b06
- SHA1: e46e93c14558e7d440b6ef8ec8613323a433624e
- SHA256: c83b3937861dbcff5b20e81516f71c07a342184a9c476967fb573422d1564bf5

Tatakai no Banka (Japan) (Rev 1).nes

- MD5: a5f6c190c174ecdad9e3cd694eee3d6a
- SHA1: 7b9fb88fdcb199d88eb8c332bc16e129595fa88d
- SHA256: 5283ad78b39ff9ed8a7daf7fe294c4462eea5372a20b76a9acce1d059cd5225b

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 2, 8x16K PRG, CHR RAM. NMI $C175, RESET $C100, IRQ $C100

Status: **from code, not yet run.**

Pad routine: bank 7 $C010. Held $07F4/$07F5, previous $07F6/$07F7, current player $07F8/$07F9.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Result: no secret codes found

The title has three choices ($03CF). Pressing Select steps through them and Start accepts.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| bank 4 $A356 | Select | next title choice |
| bank 4 $A37B | Start | accepts it |
| $C20D | Start | pause |
| $C7F0, $C83C | Select | leaves the demo and other screens |
| $D2E3, $E25A, $E7BB | D-pad, A, B | moving and fighting |

### Version: PRG1

Same result. Only 1 byte differs ($C3AF).
