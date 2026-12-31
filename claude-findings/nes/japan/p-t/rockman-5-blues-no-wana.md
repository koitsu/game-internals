# Rockman 5 - Blues no Wana! (J)

Rockman 5 - Blues no Wana! (Japan).nes

- MD5: a850e746c243b873c6e558605b378908
- SHA1: 1616c4b3b25b6dbb14eee506f0eca32e7e477f3b
- SHA256: fa2e8b0afe8d8b9a4debefba71d53d0ada93768df58b8dc887de0f9f1ef6f69a

## Secrets

No secret that you can use was found. STAGE SELECT is a line of the ordinary menu after game over.

The makers had test buttons on controller 2 (stop the game, walk through walls, no damage and more), but the finished game ignores controller 2, so they do not work any more.

The rest of the game was only checked by a script, and nothing was tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $C000, RESET $FE00, IRQ $C169.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 15 $C2F0. Buttons in `$14`, `$10`, `$0420`, `$15`, `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

The open points were read by hand later; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: STAGE SELECT. They can be part of an ordinary menu; no button code that leads to them was found.

### Test buttons that are switched off

The pad routine ends at bank 31 $C33C with `lda #00; sta 15; sta 17`, so controller 2 is always "nothing pressed". These checks can therefore never be true (the same as in the [American version](../../usa/k-o/megaman-v.md)):

- Left: freeze ($DE73). Right: colour editor ($DF2A, $E4A6).
- Hold Up: walk through walls ($C4A4, $C5AD).
- Hold B: no damage (bank 14 $82A5, $82C8 and $E01F).
- Down, A: a loop at $E43E.
