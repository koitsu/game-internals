# The Black Bass (J)

Black Bass, The (Japan).nes

- MD5: 23483609cc4517382e4890f24c5d16d0
- SHA1: c95e3303909cd8d2e40e5e09d1b809527a186216
- SHA256: 308653c62a605c0fa726d0555bc7805b98e83b514bb78c4046378fe5a62e549d

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C013, RESET $C010, IRQ $C010.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 7 $C863, with copies in banks 0 and 6. `$1F` = controller 1, `$20` = controller 2; `$3E` chooses which one is used (two players take turns). Bank 7 $C848 puts the held buttons in `$0C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

NAOKI is a mark in the memory at `$0600`. If it is there, Reset (bank 7 $C036) does not write it again. It has nothing to do with the name of the player.

- Title (bank 0 $A6A2): only Start. Without it the demo comes, and Start or Select ends that.
- Fishing: A, B, Right, Left and Start (bank 7 $CD41); Select for the pause (bank 7 $C26A).
- Password (bank 0 $AB08): 24 letters with two check sums. There is no comparison with a fixed word.
- There is no secret name like MIRUN in [The Black Bass II](black-bass-ii.md) or HBMAX in the [American game](../../usa/a-e/black-bass.md): the name is not compared with anything.
