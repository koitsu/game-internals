# Famimaga Disk Vol. 6 - Janken Disk Jou (J) (disk)

Famimaga Disk Vol. 6 - Janken Disk Jou (Japan) (Disk Writer).fds

- MD5: 638186d22ca0dc03a93d858df1b14e2f
- SHA1: a10379f7f02f97a90d6b165b09b8795a65105189
- SHA256: 3163ed095b24461cd8bd3b322ee28a24736b2767f1dcbdbbe578c4952e3a297d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 1 $B89B. Buttons in `$BF`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
