# Cowboy Kid (U)

Cowboy Kid (USA).nes

- MD5: 52f00ea5955b74ce24df5cb17b840006
- SHA1: 33f035856ae0ae5341b976186812b5068fd7640d
- SHA256: 074288c7553b8334d9d6894af003ee6237ba8e86b837eb31b6d8014f2ce3e89b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $C009, RESET $FFB0, IRQ $C006.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $E2CE. Buttons in `$92`, `$93`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.
