# Super Arabian (J)

Super Arabian (Japan).nes

- MD5: e9f74b80e8d8dcc12626736ad28ebdd6
- SHA1: 2679269ca26e89ca0f546ca156d804afc7735faf
- SHA256: ded5347d6c3e3b40eefc3513f8048295db00a2cb09a06834ce6d8105b5d98c68

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $8141, RESET $8000, IRQ $81FD.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $CF17. Buttons in `$10`, `$F2`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.
