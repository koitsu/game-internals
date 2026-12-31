# Baseball Fighter (J)

Baseball Fighter (Japan).nes

- MD5: 33f827d5cd2e366a2996a21626ea3a64
- SHA1: 28e3da2b3c1bcce107c6aea454524ce0a34d3517
- SHA256: d94dc27dc3f2d9d094894f50f609825d89c07a318a0033ca794834393a2ca448

## Secrets

None found. Most of the game was only checked by a script, and nothing was tried in the emulator.

The words TEST MODE are not a hidden test: they are the end of CONTEST MODE, a normal line in the game's menu.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $C003, RESET $FFD0, IRQ $C006.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C7A5. Buttons in `$00`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The words TEST MODE: part of the normal menu

Bank 13 $9C80 is the menu GAME MODE / CONTEST MODE, followed by WATCH, TRAINING, OPEN LEAGUE, PENNANT RACE, NEW GAME and CONTINUE. The scan only found the last eight letters of "CONTEST MODE". There is no test mode text in the ROM.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: TEST MODE. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 15 $CBF5: "MIZUTANI"
