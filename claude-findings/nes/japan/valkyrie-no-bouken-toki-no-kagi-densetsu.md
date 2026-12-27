# Valkyrie no Bouken - Toki no Kagi Densetsu (J)

Valkyrie no Bouken - Toki no Kagi Densetsu (Japan).nes

- MD5: 414830dda0377f1e1d9dac3017e438d4
- SHA1: 4374adefaa1d96597b26f9af6a9f39f4f09bc75c
- SHA256: ebc7d8a42e374c77770165cca941baaa5cf18933140a516c787e08adba323789

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 206, 2x16K PRG, 4x8K CHR. NMI $FBF5, RESET $FD5E, IRQ $FD5E.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $FCF3, bank 1 $FE88. Buttons in `$26`, `$24`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
