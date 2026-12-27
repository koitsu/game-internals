# Kalin no Tsurugi (J) (disk)

Kalin no Tsurugi (Japan).fds

- MD5: abbc5ed4223547631847654266e2b595
- SHA1: 12c3e6fda77e81d0b374ff9aa5d5b984012586c3
- SHA256: 92abed345f465908cf11d003de90f3e1fe235de3b759fe5e9d6147651de75c2c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
