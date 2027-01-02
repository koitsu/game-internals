# Rollerball (U)

Rollerball (USA).nes

- MD5: e0431927fabb77c6d107629e295efc98
- SHA1: 3176158dedaa0864e0ba00335e987b183805fd1c
- SHA256: 074ba126f1baf080510ab4b635221ea49b946e636256a480bb4f82c0eea86beb

## Secrets

### A different share for the other player

In MATCH PLAY both players begin with the same points. You can give your opponent more or fewer:

1. On the page SELECT GAME choose **MATCH PLAY**.
2. On the page INITIAL SHARE move to the points that you want for player 1.
3. Hold **Right** on controller 1 and press **Start** or **A**.
4. A second page comes, **OTHER PLAYER**. Choose the points for player 2.

Without Right the second page does not come, and the game begins at once.

Confirmed: tried in the emulator with Start; A is from the code only. The Japanese version has the same secret.

The word DEBUG in the program is only part of the names of the makers ("DEBUGGERS").

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $C073, RESET $C000, IRQ $C05E.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $DF2D. Buttons held in `$0A`, new or repeated ones in `$0C`; controller 2 in `$0B` and `$0D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $C13D: "SUPRA"

### The word DEBUG

It is "DEBUGGERS" in the staff list at bank 5 $B72B.

### The second share

Bank 5 $A25F: after the choice on the first page (`$033F`), `$0A` is tested with #$01 (Right held). If it is not held, `$0340` gets the same number. If it is, the page is drawn again with text $41 as its title, and its choice goes to `$0340`. Bank 4 $8032 turns both numbers into the points.

Seen in MesenCE (1 January 2027): with Right held the page OTHER PLAYER came; with its second line `$0340` = 1, and the game began with about 500 points against 1000. Control without Right: no page, `$0340` = 0, 500 against 500.

The other uses of the buttons are ordinary: the menus, the flippers, the ball, the pause and the names for the high scores. For the Japanese version see [Rollerball (J)](../../japan/p-t/rollerball.md).
