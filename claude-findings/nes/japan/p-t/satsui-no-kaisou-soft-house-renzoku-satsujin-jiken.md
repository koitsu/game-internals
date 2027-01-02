# Satsui no Kaisou - Soft House Renzoku Satsujin Jiken (J)

Satsui no Kaisou - Soft House Renzoku Satsujin Jiken (Japan).nes

- MD5: e7cd610d8162933bd91c12a3f69c330e
- SHA1: 309f785f9a0e538d09e41ac54dd5b40707b92edd
- SHA256: 534570d41c9b9a705848bf6b4e62f8e96f66a8934f859b98501269ed6685b2a9

## Secrets

### Save without waiting for the end of a chapter

While the list of commands is open (look, ask, move and so on), press **Select and Start at exactly the same time**. The game asks if you want to save. Nothing on the screen tells you about it.

It works only in chapters 2 to 6, not in chapter 1. If you press Select a moment too early, nothing happens.

Tried in the emulator with the number of the chapter set to 2 by hand, because we did not play that far. In chapter 1 it did nothing, as the code says. The manual may explain it; we do not have it.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $CC18, RESET $FFF3, IRQ $CC06.

Status: **read in the code and tried in MesenCE;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line.

Pad routine: the controllers are read at bank 15 $CE51. Held buttons in `$06`, new ones in `$08`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 15 $D120 is the one place that reads the lists of commands. If Select is held, $D143 looks at Start: with it, $D2C9 gives back $FF as the answer, but only if the list was opened with `$C3` not 0. $EA51 opens the main list and sets `$C3` to 1 if `$06D0`, the chapter, is 2 to 6. For the answer $FF, $EA93 keeps the 14 bytes at `$06C4` and the place in the story, and goes to chapter $0A, which is the story of saving. $ED5D brings everything back.

Seen in MesenCE (1 January 2027): with `$06D0` set to 2, `$C3` was 1, Select + Start made `$06D0` $0A and the questions about saving came. In chapter 1 `$C3` was 0 and the list stayed open.

Other code: Four small routines at bank 15 `$E439`-`$E454` wait until A or B is pressed or let go.
