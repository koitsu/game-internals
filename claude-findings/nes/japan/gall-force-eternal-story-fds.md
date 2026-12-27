# Gall Force - Eternal Story (J) (disk)

Gall Force - Eternal Story (Japan).fds

- MD5: c4cbce33b4ba2968eb45afbb6f03850b
- SHA1: 0b23304cad5b64c338801b4c6da2eb45bf6818df
- SHA256: 6dc17002699e34b93fae32659109a5c57228444d0d910eb589df6219124b35ce

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $DC5A, file 1 $8040. Buttons in `$33`, `$14`, `$15`, `$2B`, `$12`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
