# The Adventures of Captain Comic (Color Dreams)

Captain Comic - The Adventure (USA, Brazil) (En) (Unl).nes

- MD5: b561ccf749d2b0a430a3660b28462009
- SHA1: 3217638a883fa4193be45545c829d48755c8ce7a
- SHA256: dc5de09dd4812d71d004dfa27b38965eebdb89b1e5e1e5eb2bca015df1d140b8

## Secrets

No secret button code that works was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

The game notices if you hold **A + B** while you press Start on the title screen, but nothing happens.

## Technical details

Mapper 11, 4x16K PRG, 8x8K CHR. NMI $FD7F, RESET $FE9A, IRQ $FE96.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 1 $BA2A. held `$0200`, new `$0201` (pad 1); `$0202`/`$0203` (pad 2). The bank is mapped at $C000 when it runs, so the routine is called as $FA1B.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: a title-screen check that does nothing

Holding **A+B while pressing Start** on the title screen sets `$0343` to 1 ($D0C3, file bank 1 $90C3). Nothing in the program ever reads `$0343`, so the game is the same with or without
it. It is probably the rest of a developer option.

There is no table of buttons and no counter of correct presses.

### Other checks

Start pauses the game. A, B and Select are the normal controls.

### Reset

No signature in RAM and no reset trick.
