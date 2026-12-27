# Replicart (J) (disk)

Replicart (Japan).fds

- MD5: 1bab06ab58d3e80cc7b3a4864b332182
- SHA1: 46c894f532ab9a4b11dbc4166a8bb807253bdcf5
- SHA256: 45cb8bdece44bb55eadc698c29c0944298909c18a0cd9920a8cba669845c30bb

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 7 $6590. Buttons in `$F8`, `$F5`, `$56`, `$F6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
