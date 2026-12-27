# Topple Zip (J) (disk)

Topple Zip (Japan).fds

- MD5: c8624f3bcf49d77b55af05baab88c074
- SHA1: 0d02020d3250a252f26e963f23674df39be8bdb8
- SHA256: d03ec3ec1701ecd9fb31d4a61c087f00818c4409a93ac32e37072220bc427670

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 11 $6AA2. Buttons in `$3E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
