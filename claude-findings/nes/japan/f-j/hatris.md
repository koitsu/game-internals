# Hatris (J)

Hatris (Japan).nes

- MD5: 5cbfa594d2aac44d66148ed5a110cb18
- SHA1: 9ce58457a8847eaec01f73d43b5e889cd91d838c
- SHA256: 45088828d1ac32dc126f95b9e2eb82142bf4ece9329f4f512ec81862837477d3

## Secrets

### Jump to the end scene

1. Wait for the title screen.
2. On controller 1, hold **B + Select + Left** together, and no other button.

The game jumps to the scene at the end: a picture of the sea with a balloon, and the names of the makers (CREDITS) below.

Confirmed: tried in the emulator.

### Something changes with Down + Start (not certain)

1. On the title screen, hold **Down** on controller 1.
2. Keep holding and press **Start**.

This sets a switch that changes at least the music and one picture tile. What else it does is not known.

Tried in the emulator: the switch is set, but no difference was seen.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C100, RESET $C000, IRQ $C17C.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: not found by the scan.

### Buttons, read by hand

Correction: the scan did not find the pad routine. It is at bank 7 $C76A and $C78C. Results: `$0320` = controller 1 held, `$0321` = controller 2 held, `$0322`/`$0323` = new presses. A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: end scene from the title screen

Title loop at bank 0 $804C to $8078: `lda $0320; cmp #$62; beq` (62 = B + Select + Left, exact) leads to `jmp $C090`, then $C57B and bank 3 $8000. Bank 7 $C522 runs the same routine at the end of the game, before it restarts with `jmp $C000`. That it is the ending is a conclusion from this.

### Secret: Down + Start

In the same loop, Start with Down held writes 2 instead of 0 to `$03AB`. Uses: bank 7 $C4C7 (sound number $16 instead of $10), bank 2 $868B (index into the table at $A091), bank 1 $8141 (a tile).

### Result: not checked

The scan did not find where this game keeps the buttons, so nothing can be said about secret codes. The code has to be read by hand.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $C3A6: "AKIRA KOBAYA"

Seen in MesenCE (26 December 2026): on the title the buttons lead to a picture of the sea in a frame with a balloon and the word CREDITS below: the credits. `$0320` was 0 when read.

Seen in MesenCE (26 December 2026): Down + Start set `$03AB` = 2 (0 without Down). The next screen (STAGE, MUSIC, SHOP) looked the same both ways. A game was not played.
