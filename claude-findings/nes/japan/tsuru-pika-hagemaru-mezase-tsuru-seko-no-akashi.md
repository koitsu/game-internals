# Tsuru Pika Hagemaru - Mezase! Tsuru Seko no Akashi (J)

Tsuru Pika Hagemaru - Mezase! Tsuru Seko no Akashi (Japan).nes

- MD5: cbc2726752423c11e800cabbe17339db
- SHA1: 3b867c752effc64996d8734b6f5482602193e65f
- SHA256: c9c3efe5edd093f43788dc6568d12dc5a59c61189c43d2cffb9f6da57f5eee9e

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 18, 8x16K PRG, 16x8K CHR. NMI $FBF0, RESET $FE29, IRQ $FE00.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FD1A. Buttons in `$F5`, `$041F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
