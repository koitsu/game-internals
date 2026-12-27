# The Hunt for Red October (U)

Hunt for Red October, The (USA) (Rev 1).nes

- MD5: bc5a527cec42e8558966bab4749f176a
- SHA1: c27972958be79aae7a7aea0779836f1f473a209e
- SHA256: d727e3b9ac47c304b908d2b7af6bee223af02b2a510fd5c2d74605b8bd954c81

Hunt for Red October, The (USA).nes

- MD5: bfb20ad4cadb9b924c18fb6ffb141014
- SHA1: 04129f5407e239cea3e3aa7594ab27539013f2b5
- SHA256: 2a7f5867315db1766b967195175732fee1f83b97e319656c95fc9cf2562c70c4

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $EB91, RESET $EAFF, IRQ $EDF7.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $DF86. Buttons in `$47`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $EB8C, RESET $EAFF, IRQ $EDF2.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Hunt for Red October, The (USA) (Rev 1).nes`.
