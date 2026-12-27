# Snake Rattle N Roll (U)

Snake Rattle n Roll (USA).nes

- MD5: 9e375400ae1981754b112fbe7c32a1a1
- SHA1: 65eb0f5402fc5fba4305a33f0ed9a16fcfbc9fee
- SHA256: 4e456a9b3872631f9937f2e14747022fe7a91a9dd9b4773ab326715411cc73a9

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 2x16K PRG, 4x8K CHR. NMI $FF81, RESET $FFF1, IRQ $FF80

Status: **from code, not yet run.**

Pad routine: bank 1 $D279. Held $16/$17, new $18/$19.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Result: no secret codes found

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $8587 | Select, Up, Down, Start | title, number of players |
| $8DAC | Start | pause |
| $8E9E | Start | continue |
