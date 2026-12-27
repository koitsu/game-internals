# 10-Yard Fight (U)

10-Yard Fight (USA, Europe).nes

- MD5: 7b1d38579ede25e20b3aaf870be69c42
- SHA1: 67f60e1d139dd85baef455b3b1228fbb5059bdaa
- SHA256: d32fbacaa21b9c99f9d0e84b91ffec935534f6fdca2dbb0cd1d1ef2e870eefdf

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8471, RESET $8000, IRQ $84FF.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 0 $8E4E. raw `$EB`/`$EC`, previous `$ED`/`$59`, new `$E9`/`$EA` (pad 1 / pad 2).
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button codes

There is no table of buttons, no counter of correct presses and no combination of held buttons that does anything special.

### Other checks

| Where | Buttons | What they do |
|---|---|---|
| title | Up / Down | number of players (`$33` bit 7) |
| $CB37, level screen | Up / Down / Select, then Start | choose level 0-4 (`$2D`) and begin |
| in play | Start | pause |

### Reset

No signature in RAM and no reset trick. The level returns to 0.
