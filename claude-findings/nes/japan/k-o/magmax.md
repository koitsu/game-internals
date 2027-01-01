# Magmax (J)

Magmax (Japan).nes

- MD5: 180b71175a9f97fd6aa070f67a356e90
- SHA1: af01b2093cec548c33efb59e9061c5ccc990efeb
- SHA256: 7664c32e8b20ee113cab9f52d8ad955d5d959724924845b6c9868b5f8915873b

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $BD76, RESET $BC76, IRQ $BC76.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 1 $CF92. Buttons in `$54`, `$56`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The game compares a piece of its own program with a copy in the RAM to see if it was already running before Reset.

Title: Select chooses 1 or 2 players, Start begins. Start pauses. Start or Select ends the demo and the score page. The American version does the same.
