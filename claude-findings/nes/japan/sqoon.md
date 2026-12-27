# Sqoon (J)

Sqoon (Japan) (Rev 1).nes

- MD5: 087bfaee8de28c5f919eefc6bab194ff
- SHA1: 7f5e0c6f75de5381ee6f4ed97aeac92b0fceff9c
- SHA256: 8a40a97174e28ff55b1bf898a7c33b1fa19ad1215d4fa2cb230b0e694e6dbbc0

Sqoon (Japan).nes

- MD5: faa16a71eca9e5f627613f8b6d9c72a8
- SHA1: dd9399f604993303e5c4b396a3c4dc8a571a326a
- SHA256: 415c0b96c5b97796c4f52c3a550f24b2dc778a503907be35ed62194e9edcff18

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8055, RESET $8041, IRQ $8132.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8167. Buttons in `$21`, `$1F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8055, RESET $8041, IRQ $8132.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Sqoon (Japan) (Rev 1).nes`.
