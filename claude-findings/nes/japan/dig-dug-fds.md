# Dig Dug (J) (disk)

Dig Dug (Japan) (Disk Writer).fds

- MD5: 30836ab26d11e949bdfb6869a8294ec0
- SHA1: 84d8726d3920e03d42f76613cee378eb97e731f1
- SHA256: 1e49458498f5f01cca5a6d7d06cd10e3e998efef9618e43fdb15e978239d64eb

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $029A, file 0 $0521. Buttons in `$03`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
