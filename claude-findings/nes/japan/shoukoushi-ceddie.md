# Shoukoushi Ceddie (J)

Shoukoushi Ceddie (Japan).nes

- MD5: 3ebdb7adb3cd2d540c295bda8682a870
- SHA1: 998ce022dd4895daf6c7cc560b80baf58f233030
- SHA256: 06bbff6dddba577cac960a3df75d6c9ad3d0862073067ede0cb8f64a6ab849f1

## Secrets

### Leftover: sound test

A test loop for the sounds is in the game: with **A + B + Select + Start** held it plays the next piece for each press of A, and the next effect for each press of B. It never ends, so the game has to be reset. When exactly the game looks for these buttons was not found.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C003, RESET $FF82, IRQ $FF81.

Status: **read in the code.** Nothing was run.

`$14` held, `$16` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 15 $F4A2 (a copy in bank 7 at $B4A0): `$14` = $F0 enters the loop; A plays number `$0100` through $F95C, B number `$0101` through $F9B8. $CF47 points to it when `$47` is odd and `$46` at least $F0; bank 7 $B0FF calls $F49D.
- Microphone, bank 15 $DD91: with an address in `$7E60`/`$7E61`, noise sets `$7E5F` and the program goes on at that address ($DC64). This is an ordinary way to answer in the story.
