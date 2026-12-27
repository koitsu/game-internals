# Mighty Bomb Jack (J)

Mighty Bomb Jack (Japan) (Rev 1).nes

- MD5: 9d0fa1ed1765ceee1d6246443589b06c
- SHA1: b55e005f52cdfd8a53a691d76f326ac17d7a99d1
- SHA256: 6825b592efbfbfb4cbe32c6e996e428ba9c37f0c39fe13bfae507c8ca9ba6454

Mighty Bomb Jack (Japan).nes

- MD5: 9ece2a5f04e30de9e2dfd118a0f21592
- SHA1: 946f226baac20c1d3060258d0c85f7c92f3aaa2e
- SHA256: 768aff75305edca059859489416e50f1a17143291f97cd617b1676d95d955797

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 185, 2x16K PRG, 1x8K CHR. NMI $8076, RESET $8000, IRQ $8076.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8838. Buttons in `$0308`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 185, 2x16K PRG, 1x8K CHR. NMI $8073, RESET $8000, IRQ $8073.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Mighty Bomb Jack (Japan) (Rev 1).nes`.
