# Ninja Jajamaru - Ginga Daisakusen (J)

Ninja Jajamaru - Ginga Daisakusen (Japan).nes

- MD5: 46a95a93a5add5fdbfe03cee0afee66d
- SHA1: 8e2100be608f00d747ba54e8a8dd807aa128f129
- SHA256: 8f7bd22afcfd85a9d84333838751a9ae63a9b9fd892f373db88e94639ef64f42

## Secrets

None found. The word DEBUG in the game belongs to the credits: it names the people who tested the game.

This comes from reading the game's code; nothing was tried in the emulator.

## Technical details

Mapper 18, 8x16K PRG, 16x8K CHR. NMI $FC1C, RESET $FB60, IRQ $FDC7.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FAEE. Buttons in `$F7`, `$F5`, `$08`, `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The word DEBUG

It is a line of the credits, at bank 1 $9D9E.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.
