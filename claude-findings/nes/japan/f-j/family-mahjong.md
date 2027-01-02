# Family Mahjong (J)

Family Mahjong (Japan) (Rev 1).nes

- MD5: d22dd9318aa261aea044361afb3a63e6
- SHA1: 9fd896c9e5389adff8f8e8c09fbb0f43d9debce6
- SHA256: 41ffca6fa1a6067ecd0ba9d1cf8938799f84b83b151dde679a65bd57c5210daf

Family Mahjong (Japan).nes

- MD5: 6bc7bad1757fd1aa75e788ae3641fd6a
- SHA1: e6cfe1ba4ba0a28fdebf410b896c199066d60a35
- SHA256: 2ef3c3e4f742b724c70564c0c19604fb1e0678b5d32984edda4fd3bd755b5cca

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $F75B, RESET $F610, IRQ $F610.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 7 $F898. New buttons of controller 1 in `$07`; those of controller 2 (`$0A`) are never used.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Every button test wants one button, or one of a few. The addresses are those of Rev 1:

- $F6AD: Select and Start on the title. $F862: Select or Start ends the demo.
- $F836 and $F849: Start for the pause. Only this is read in the pause; the trick with the moving table in [Family Mahjong II](family-mahjong-ii-shanghai-e-no-michi.md) is not in this game.
- $C41F to $C46D and $C53E to $C5AA: the play. Up, Down, Left and Right make the calls, Select opens another page ($CCC2), A and B throw or win.

Both versions have the same 26 tests of `$07`, in the same order.

Reset clears the memory and looks at no buttons. There are no names or passwords.
