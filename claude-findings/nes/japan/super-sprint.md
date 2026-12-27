# Super Sprint (J)

Super Sprint (Japan) (En).nes

- MD5: 3b52e6f86be29a3b9116b3dc018e591a
- SHA1: e24b17114dcf725436eb307a6349b460b11d36b2
- SHA256: eea3b83ed7a2f8a81187393fffb1749fc3e854c5909e9dfa3cfcbb402c6fea22

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 4x16K PRG, 8x8K CHR. NMI $DF8F, RESET $F898, IRQ $F8FC.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 3 $DB94. Buttons in `$D0`, `$D1`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
