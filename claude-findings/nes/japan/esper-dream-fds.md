# Esper Dream (J) (disk)

Esper Dream (Japan) (Rev 1) (Disk Writer).fds

- MD5: 04c4e31313c6de3ce200f4a11f1fb96e
- SHA1: fec1bd715e6c117fe3214e3a7f5ecedc7323bac7
- SHA256: 980aeebe5406e05495c1977d1c1cb3a7ea0552043c42f1a1cf793a9e02bfdc1a

Esper Dream (Japan).fds

- MD5: c1251dcfa90080fdb6b315259708ce11
- SHA1: c53ff36943e86e9c78fc160221718f33d22ea702
- SHA256: 3928bb8c5e55b4a4060f4f587c114723dd526da30fbdcbdb5a2a2cdb8ec964a1

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$3E`, `$3C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Famicom Disk System image, 2 sides. No mapper.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Esper Dream (Japan) (Rev 1) (Disk Writer).fds`.
