# Rockman 5 - Blues no Wana! (J)

Rockman 5 - Blues no Wana! (Japan).nes

- MD5: a850e746c243b873c6e558605b378908
- SHA1: 1616c4b3b25b6dbb14eee506f0eca32e7e477f3b
- SHA256: fa2e8b0afe8d8b9a4debefba71d53d0ada93768df58b8dc887de0f9f1ef6f69a

## Secrets

No secret that you can use was found. STAGE SELECT is a line of the ordinary menu after game over.

The makers had test buttons on controller 2 (stop the game, walk through walls, no damage and more), but the finished game ignores controller 2, so they do not work any more.

All places where the game looks at the buttons were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $C000, RESET $FE00, IRQ $C169.

Status: **from code: all places that look at the buttons were read; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C2F0. `$14` / `$15` = new buttons of controller 1 / 2, `$16` / `$17` = held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Words in the program

These words were found as text: STAGE SELECT. They can be part of an ordinary menu; no button code that leads to them was found.

### Test buttons that are switched off

The pad routine ends at bank 31 $C33C with `lda #00; sta 15; sta 17`, so controller 2 is always "nothing pressed". These checks can therefore never be true (the same as in the [American version](../../usa/k-o/megaman-v.md)):

- Left: freeze ($DE73). Right: colour editor ($DF2A, $E4A6).
- Hold Up: walk through walls ($C4A4, $C5AD).
- Hold B: no damage (bank 14 $82A5, $82C8 and $E01F).
- Down, A: a loop at $E43E.
