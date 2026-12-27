# Famicom Mukashibanashi - Shin Onigashima - Zenpen (J) (disk)

Famicom Mukashibanashi - Shin Onigashima - Zenpen (Japan) (DV 1).fds

- MD5: 98d5ddd9d32a72c242c33a607b7b4cd4
- SHA1: bb5ee0eef10ae3cd344205ce1ac5784cb1b4f028
- SHA256: 6a86326531ea8c4aa13ec2a351b97b680f47d86109762c5554ae6cdd1567a543

Famicom Mukashibanashi - Shin Onigashima - Zenpen (Japan) (DV 2, 3) (Disk Writer).fds

- MD5: 5dbe7253ffdf6ac83f1b5be9df1f1723
- SHA1: 76fdebe895c94be2c47714cad1db1cc9a8d5737d
- SHA256: c7ccb25f99b818c72a15eecfe2a5d00b467f95101ef8687efe81565c41d3b269

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 1 $61A1. Buttons in `$2D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: DV 2, 3, Disk Writer

Famicom Disk System image, 2 sides. No mapper.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Famicom Mukashibanashi - Shin Onigashima - Zenpen (Japan) (DV 1).fds`.
