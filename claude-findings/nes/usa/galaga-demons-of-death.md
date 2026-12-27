# Galaga - Demons of Death (U)

Galaga - Demons of Death (USA).nes

- MD5: 6e4c6f22429cea272c6edc58290347ed
- SHA1: b32a3b3fec91a9481174c5300533b2917db43a9a
- SHA256: 116ff51eabad94da0c3bf32de9d50cc84becf73814fa2bf5574676b058a0a09a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $C0C8, RESET $C000, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $C2E0. Buttons in `$46`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
