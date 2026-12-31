# Pizza Pop! (J)

Pizza Pop! (Japan).nes

- MD5: 9befb3ca6283b47b5edbb4cb4c875455
- SHA1: 76dd18619ca780ca140555c2eb165623b6758bc1
- SHA256: 9e035bcf776b12498bf72046261146febd4f24e01944c1586e05aab9b042bf64

## Secrets

None found. A script searched the game's code for unusual button checks, and the places that it found were read. The rest of the code was not read, so there may still be a secret. In the emulator only the beginning of the game was seen.

The program still holds a test menu for the pause, with a stage select. Nothing calls it.

## Technical details

Mapper 18, 8x16K PRG, 16x8K CHR. NMI $CAA1, RESET $FE3F, IRQ $CD03.

Status: **the unusual button checks that the script found were read in the code; no secret found.** Only the beginning was seen in MesenCE.

Buttons: `$2A` new, `$2B`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 7 $C14E would show and change values during the pause (B: stage `$04B3`, 0-8). Nothing calls it.
