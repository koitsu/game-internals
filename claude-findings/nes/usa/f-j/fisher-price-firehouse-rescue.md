# Fisher-Price - Firehouse Rescue (U)

Fisher-Price - Firehouse Rescue (USA).nes

- MD5: adc2c45c2093e1c1fbcdc7fcc72b41d5
- SHA1: 8085fef38a19b568954380d6d31688af4d1c7590
- SHA256: 50677eade3bdcf9d6d2d332ed8587d92fd813ce8a89ae9fa265251b7ad12bc0a

## Secrets

No secret was found. The words LEVEL SELECTION belong to the help text of the game, which says that you choose the level at the start.

Only the question about these words was read by hand; the rest of the game was only checked by a script.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $C006, RESET $C000, IRQ $C03E.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 1 $C273. Buttons in `$0420`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The words LEVEL SELECTION

They are a heading in the help text at bank 0 $AE00 to $AFFF (OBJECT OF THE GAME, LEVEL SELECTION, "PRESS BUTTON A FOR MORE HELP"). It is ordinary text.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: LEVEL SELECT. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
