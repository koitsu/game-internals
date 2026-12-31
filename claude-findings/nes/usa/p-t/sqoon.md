# Sqoon (U)

Sqoon (USA).nes

- MD5: 19c161ecb717701b0a5a31036adc9c9e
- SHA1: 9724d5201943af2a6f77915bda1c5e5f194b799d
- SHA256: 1e8cda20a7a12e256ca1d03e29db89bb1338e516e8d80e9427ab8750b78ac99f

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8014, RESET $8000, IRQ $80F1

Status: **from code, not yet run.**

Pad routine: $8103. Held $1F, new $21. One controller is read at a time, picked by $55.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Result: no secret codes found

### Leftover: Select does nothing

At $8F82 the game tests Select during play, but both results go to the same place. Whatever it did was taken out.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $8404, $8490 | Select, Start | title |
| $8A7E, $907F | Start | pause |
| $8F6B, $8F74 | A, B | the two shots |
| bank 1 $F6ED | B held | changes one value ($4D) of a sound effect |
