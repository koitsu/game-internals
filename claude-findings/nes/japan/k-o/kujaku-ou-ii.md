# Kujaku Ou II (J)

Kujaku Ou II (Japan).nes

- MD5: eb901acb2106a9145a8f2d8c8807f691
- SHA1: 42f6d96a0f83a0f43ffa1a14c9b2ba2e53c9925c
- SHA256: 53e0f54a394e0698e415bfbbce4fce35ef86b3bdacbcb9ba1fd0083b3c05a06f

## Secrets

None that a player can reach. The game still contains a test menu (STORY SELECT, DEBUG ON/OFF and a sound test), but nothing in the program opens it any more.

This comes from reading the game's code; nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $8103, RESET $FFBC, IRQ $8106.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8489. Buttons in `$F5`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### The leftover test menu

"STORY SELECT", "DEBUG -OFF-" and "B-PUSH TO SOUND TEST" belong to the screen at bank 0 $91BC: A starts, Select switches `$DB` (debug), Up and Down change the story `$B3`, B opens the sound test at $AB31. No call, jump or table leads to $91BC. The normal start (`jmp $9192` at $839B) passes it by and always sets `$DB` = 0 ($91B0). Buttons: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: DEBUG, SOUND TEST. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
