# Kinnikuman - Kinnikusei Oui Soudatsusen (J) (disk)

Kinnikuman - Kinnikusei Oui Soudatsusen (Japan) (Rev 1) (Disk Writer).fds

- MD5: e5237686150960dd8817bacb7fb34f9b
- SHA1: c05052aa34ade9b7b2f869cc582d0ea623947876
- SHA256: 7a3b0d577bb63cb001daa96b9a84a6efbf830a79d4ae216086b93bbe21ce78c9

Kinnikuman - Kinnikusei Oui Soudatsusen (Japan).fds

- MD5: 28920491fd0bb1b2e71eebe935065391
- SHA1: da5d782d773fc15e371f6bb75ddf8a108c5dfe8f
- SHA256: 44e98639805720dd97185e9091bdf2499a75967bb00847be85674d44b8458192

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $6718. Buttons in `$65`, `$66`, `$62`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Famicom Disk System image, 2 sides. No mapper.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Kinnikuman - Kinnikusei Oui Soudatsusen (Japan) (Rev 1) (Disk Writer).fds`.
