# Knight Move (J) (disk)

Knight Move (Japan) (Rev 1) (Disk Writer).fds

- MD5: 1eb851f60fc09f3d5b61ea16e13b71c6
- SHA1: ac81cecd0c99cb7657681ad11d530c673941b59f
- SHA256: c7f243b0205d259921282095a9a07119f0ade548da700ab36d6d28e5466f53d7

Knight Move (Japan).fds

- MD5: 0f0d8b304aae0b9881f1170de51e077f
- SHA1: 05309e52a571ae1b9361acbd404edc54474a6ff8
- SHA256: 96fd48e83af146a2bc64a75a57bdd049d546d643bbe0104a4500a637971c04cb

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Famicom Disk System image, 1 side. No mapper.

Scanned in the same way. Buttons in `$F5`. The addresses can be different from the first ROM.

The addresses above the version sections are those of `Knight Move (Japan) (Rev 1) (Disk Writer).fds`.
