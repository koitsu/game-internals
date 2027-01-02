# Shikinjou (J)

Shikinjou (Japan).nes

- MD5: d2b173c03655258aa42919374d699240
- SHA1: 46bc15e30d2ac5a9333b7fab85669d1c33f2e711
- SHA256: 8656ef0a7bd47705a8a31ac003e7c0f01be75c2dd2a26779bb1e72ddd98eec79

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C006, RESET $FFB0, IRQ $C003.

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 7 $D3A5. Held buttons in `$8E` ($D38B); $D379 makes a number for the direction from them, `$8D`. Controller 2 is not read.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- Bank 7 $E5AC: Start on the title. $DA02: Start for the pause.
- Bank 7 $DA75: B opens the menu and A takes moves back.
- Bank 7 $EBF2: the menu with six lines. The next stage can be chosen only up to the highest that you reached (`$07F0`, `$07F1`).
- Bank 7 $F224: the password of eight digits, which are four numbers below 35. They hold the stage, the kind of game and one free number that hides the others. It accepts any stage up to 150, and there is no special password.
