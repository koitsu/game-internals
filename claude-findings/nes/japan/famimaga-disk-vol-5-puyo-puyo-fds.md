# Famimaga Disk Vol. 5 - Puyo Puyo (J) (disk)

Famimaga Disk Vol. 5 - Puyo Puyo (Japan) (Disk Writer).fds

- MD5: 689509a8c0340687b026e3c5bf09657b
- SHA1: b1cc1db5235381f1a33af7c42dded562be8f9c46
- SHA256: 7270931ee7a75784947b924ed34d1f050c528993faf846d7f24204d89ccd6a49

## Secrets

### Empty field

On the options page with 1PLAYER chosen, hold **A + B + Up** and press **Start**. By the code the game opens with an empty field in which nothing falls, as in the cartridge version.

Not tried yet: this comes from reading the game's code.

## Technical details

Status: **read in the code.** Nothing was run. In MesenCE only the title and SET SIDE B were seen.

Pad routine: the controllers are read at file 2 $6284, file 4 $618D. Buttons in `$26`, `$27`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

File 14 $60E9: `$28` with the bits $D8 and `$79` & 3 = 0 call $788C and jump to $6204. This is the same code as in the cartridge (bank 6 $8152 there), where it was confirmed.
