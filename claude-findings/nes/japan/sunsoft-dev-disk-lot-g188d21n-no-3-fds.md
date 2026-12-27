# Sunsoft Dev Disk Lot - 'G188D21N' no. 3 (J) (disk)

Sunsoft Dev Disk Lot - 'G188D21N' no. 3 (Japan).fds

- MD5: b5c3852ded92250200e8977200393cbd
- SHA1: 7c0beb1a009a56d56f1b27432f44a067716d2941
- SHA256: f1d86fed93401c89f4b673062e61332a01355e811debce94cb7b8e8064b91a5a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F8`, `$F5`, `$F6`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
