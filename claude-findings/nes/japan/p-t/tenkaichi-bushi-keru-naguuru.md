# Tenkaichi Bushi - Keru Naguuru (J)

Tenkaichi Bushi - Keru Naguuru (Japan).nes

- MD5: 48f8ffe105f409f6f8d83c199f94fda7
- SHA1: d8cf617ee52b34fa2b8813b7f84c575b50ea76e6
- SHA256: d2f3daa866ee3b4c64d41480eb9a1e772a0c42ec43c7e860bc4ceaeabe75cb6c

## Secrets

None found. All places where the game looks at the buttons were read in the code. Nothing was tried in the emulator.

One small thing: **B** on the title screen starts the demo fight at once. Otherwise it comes only after some waiting. (From reading the code.)

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $FC90, RESET $FC00, IRQ $FC00.

Status: **from code: all places that look at the buttons were read; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FFAC. `$10` = held, `$13` = new (controller 1), `$14` and `$17` for controller 2.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The counting at bank 7 $C62A is a menu with five lines. The word that the script found is the mark of the save RAM or of the RAM after Reset.

Title, 7:$C1DD: `$13` with A, Select or Start opens the menu; B (7:$C1EB) goes on to the demo without waiting for the timer `$06FF`. Reset (7:$FC00) clears the memory and looks at no buttons.
