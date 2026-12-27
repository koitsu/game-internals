# Magma Project - Hacker (J) (disk)

Magma Project - Hacker (Japan).fds

- MD5: 6a9c62a58fdd4b51046087ed0740bf3b
- SHA1: cb01b505c6ba56956f723816e238ee1d7255f8fe
- SHA256: eb614dd2209665576d9a3cf7b1fa45eb2c6a222a56885f300f5b742bcc6e7197

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $96E6. Buttons in `$82`, `$83`, `$84`, `$85`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
