# Tantei Jinguuji Saburou - Shinjuku Chuuou Kouen Satsujin Jiken (J) (disk)

Tantei Jinguuji Saburou - Shinjuku Chuuou Kouen Satsujin Jiken (Japan) (Rev 1) (Disk Writer).fds

- MD5: 6d4ee862caa3cddaa9993304e1484278
- SHA1: 1bf061afbc29bb6a89e397230e508f1d3233321b
- SHA256: 5bcd86618a92426f53532d4754f0fbcfbfb52247a3498a5d62446115cb38ecc5

Tantei Jinguuji Saburou - Shinjuku Chuuou Kouen Satsujin Jiken (Japan).fds

- MD5: 6d235e48e56f22f933cea9b2f06da909
- SHA1: 4d9ba804201fa35c3d5a509095f5e0176b5f2ba8
- SHA256: 9f15f1b081c4b879e5682217bad22b2a8b2545177db012af9f5c37901459a2cc

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 9 $6108. Buttons in `$28`, `$22`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Famicom Disk System image, 2 sides. No mapper.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Tantei Jinguuji Saburou - Shinjuku Chuuou Kouen Satsujin Jiken (Japan) (Rev 1) (Disk Writer).fds`.
