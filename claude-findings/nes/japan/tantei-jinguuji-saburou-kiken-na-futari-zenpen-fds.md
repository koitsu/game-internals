# Tantei Jinguuji Saburou - Kiken na Futari - Zenpen (J) (disk)

Tantei Jinguuji Saburou - Kiken na Futari - Zenpen (Japan).fds

- MD5: f5fa6390e45aa7203502eea9d35ee552
- SHA1: ef071edf563e9cb9776b625ed824448c4fcb4862
- SHA256: a7611556254fcaa256fffc4a8415371414df4dd311f4acc44c94f189191a2229

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$28`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
