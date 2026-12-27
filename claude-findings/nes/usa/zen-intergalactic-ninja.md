# Zen - Intergalactic Ninja (U)

Zen - Intergalactic Ninja (USA).nes

- MD5: 296b47ee181af372f2278fd54d69f851
- SHA1: 3b82dcec503ad65ffac74eb8c1d3eef894236d96
- SHA256: 25fb9ab59198f7f6856483ef5efd5764e06d0974eeaf0ac64b0d57e280dcac10

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F5E4, RESET $F593, IRQ $FCB8

Status: **from code, not yet run.**

Pad routine: bank 7 $F727, read twice. New $52/$53 and $F5/$F6, held $54/$55 and $F7/$F8.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Result: no secret codes found

There is no Konami code or any other list of buttons in this one.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $F7D6, $F7EC | Select, Up, Down, Start | title |
| $F839, $F86E | Start, Select | skips the intro |
| $E393 | Start | pause |
| bank 4 $804B, $80AE | any button held | text runs faster |
| bank 5 $BEE4 | Up, Down, A, B, Start | continue screen |
| bank 6 $8B5C-$AC9A | all | moving and fighting |
