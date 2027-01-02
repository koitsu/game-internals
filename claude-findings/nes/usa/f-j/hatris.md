# Hatris (U)

Hatris (USA).nes

- MD5: 27ff370e2071efb891e95be909874f11
- SHA1: b6a6d5b39044f35771564e6889a5371de42255a3
- SHA256: 4f748afce2d85c3af2f7f9bd19f5c36c276ca5b5e64f532c203855530d85e0a6

## Secrets

### TURBO mode

1. Wait for the title screen with the word HATRIS.
2. Hold **Down** on controller 1 and press **Start**.
3. Choose shop, music and stage as usual.

In the shop you now see the word **TURBO** on the right, and the man below it wears other colours. When you sell five hats, the game leaves out the little scene and goes on at once, about two seconds earlier than normal. The hats do not fall faster.

Confirmed: tried in the emulator. For the sale, four hats were put on the pile by hand.

### Jump to the end scene (does not work here)

In the [Japanese version](../../japan/f-j/hatris.md), B + Select + Left on the title shows the credits. The American game still looks at these buttons, but does nothing.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C20B, RESET $C000, IRQ $C292.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $C90B and $C931. `$0320`/`$0321` = controller 1/2 held, `$0322`/`$0323` = new presses. The routine at bank 4 $8442 (`$98`, `$9A`) belongs only to the company logo at the start.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

3:$9140 and 3:$9E27 compare the time `$6CC8` with lists of moments in a scene. 7:$C410 is the mark AKIRA KOBAYASHI in the save RAM.

### TURBO

Title loop, bank 0 $8150 to $816A: Start with Down held writes 2 instead of 0 to `$03AB`. Its uses:

- bank 1 $829E: puts the word TURBO on the screen.
- bank 7 $CC96: other colours for the figures ($CD1F instead of $CD0F).
- bank 2 $B4FE, called at $83CC after a sale: returns at once instead of playing the scene.
- bank 1 $A262 and $A2BD: stored with the entry in the high-score list.

Seen in MesenCE (1 January 2027): Down + Start on the title: `$03AB` = 2, TURBO on the screen; control with Start alone: 0, no word. In one game, four hats like the falling one were written to the pile at $7100 and `$03AB` was set by hand. With 2 the scene ($B503) did not run and the next hat landed at frame 2094; with 0 it ran, and the hat landed at frame 2210.

### B + Select + Left

Bank 0 $8153 still compares `$0320` with #$62, but the branch after it was taken out, so the result is not used. In MesenCE the title stayed when the three buttons were held for 60 frames.

The 3 letters for the high scores (bank 1 $A4DE) are not compared with any name.
