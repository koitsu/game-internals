# Kanshakudama Nage Kantarou no Toukaidou Gojuusan Tsugi (J)

Kanshakudama Nage Kantarou no Toukaidou Gojuusan Tsugi (Japan).nes

- MD5: 68f9cad1ccc767db8c75e57e47a056a1
- SHA1: 54eb73c4a3d2b20a6d9b0d772776d89e567efb44
- SHA256: adb2f6ccd04918a545a5ff5ff0b76a24ca371fa71c9e47c4acc57771dc79dfc9

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 184, 2x16K PRG, 2x8K CHR. NMI $825C, RESET $8000, IRQ $82FE.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 0 $83EC. `$F0`/`$F2` hold the buttons, `$F4` the ones before.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret codes found

| Where | What it does |
|---|---|
| Bank 1 $D019 | Title: Select chooses the players, Start begins |
