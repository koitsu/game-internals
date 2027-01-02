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

### Fast mode

1. Wait for the title screen.
2. Hold **Down** on controller 1 and press **Start**.
3. Choose as usual and start the game.

The hats fall much faster, the music is different, and the shop has another letter. No word tells you about it; the American version calls its own form of this mode TURBO.

Confirmed: tried in the emulator. The music is from the code only.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C100, RESET $C000, IRQ $C17C.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $C76A and $C78C.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Buttons, read by hand

Results of the pad routine: `$0320` = controller 1 held, `$0321` = controller 2 held, `$0322`/`$0323` = new presses.

### Secret: end scene from the title screen

Title loop at bank 0 $804C to $8078: `lda $0320; cmp #$62; beq` (62 = B + Select + Left, exact) leads to `jmp $C090`, then $C57B and bank 3 $8000. Bank 7 $C522 runs the same routine at the end of the game, before it restarts with `jmp $C000`. That it is the ending is a conclusion from this.

### Secret: Down + Start

In the same loop, Start with Down held writes 2 instead of 0 to `$03AB`. Uses: bank 7 $C4C7 (sound number $16 instead of $10), bank 2 $868B (the falling speed `$03E0`: another column of the table at $A091), bank 1 $813F (the letter of the shop), and bank 1 $ACEC and $AD47 (stored with the high score).

Bank 7 $C3A6 compares the mark AKIRA KOBAYA in the save RAM.

Seen in MesenCE (26 December 2026): on the title, B + Select + Left leads to a picture of the sea in a frame with a balloon and the word CREDITS below.

Seen in MesenCE (1 January 2027): after Down + Start, `$03AB` = 2 and in play `$03E0` = $5E; after Start alone 0 and $0E. In the same time the hats had fallen much further.

The [American version](../../usa/f-j/hatris.md) has the same switch, but there it does not change the falling speed, and its B + Select + Left does nothing.
