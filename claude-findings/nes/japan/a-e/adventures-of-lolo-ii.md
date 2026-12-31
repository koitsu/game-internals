# Adventures of Lolo II (J)

Adventures of Lolo II (Japan).nes

- MD5: 19dd5c440d1915bee7a89c1f590bf9f4
- SHA1: 8a90003596d7b5e9fbfa92c0e0c0c6fbdf604869
- SHA256: b0487bd43116aba75eea2ffcb336db3c472dd6a229f0e0a6808d34ca6508c86e

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

The password check was not read. There may be special passwords, like those in [Adventures of Lolo (J)](adventures-of-lolo.md).

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $D6E1, RESET $FFF0, IRQ $D74E.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $D6C7. held `$08`/`$09`, new `$0A`/`$0B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes found

There is no table of buttons and no counter of correct presses. I did not go through the password check, so special passwords like those in
[Adventures of Lolo (J)](adventures-of-lolo.md) are possible.

### Reset

No reset trick.
