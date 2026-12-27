# Deja Vu (U)

Deja Vu (USA).nes

- MD5: 8a4e0e04d747238454d620a80b22e7fa
- SHA1: 3e86521b882354b1a6639a35ace7e3c92708c6cf
- SHA256: 117198233a3d248bb950fead20a4d6722562314fa0c8e0319a7f087dcc70d7f9

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

Things to find by using items in the story were not looked at.

## Technical details

Mapper 4 (MMC3), 8x16K PRG, 32x8K CHR, battery save. NMI $EC9A, RESET $E800, IRQ $EB40.

Status: **from code, not yet run.**

### Controller reading

$EB41 reads both pads twice until they agree. Pad 1: new presses $F5, held $F7. Pad 2: $F6 and $F8.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

$EB41 is called from 15 places. All of them make a plain check of one button or one group of buttons.
None keeps a history of presses, asks for a combination, or uses pad 2.

### Other checks

| Where | What |
|---|---|
| Bank 2 $8428 | Title screen: A, B or Start continues |
| Bank 2 $86D9, $8718, $8A69 | Start and save-slot menus: Up/Down and A |
| Bank 6 $95AC, $9958 | Pointer movement and choosing |
| Bank 6 $99E5 | Three-step setting $91: Up/Down change it, other buttons leave |
| Bank 6 $B2E0 | Waits for A |
| Bank 7 $E257, $E422, $E460, $E46C, $E4AE | Text: A (or B) to continue or speed up |

This covers controller secrets only. Things to find by using items in the story were not looked at.

### Reset

RESET clears all of $0000-$07FF and starts over. It counts nothing.
