# Doraemon (J)

Doraemon (Japan) (Rev 1).nes

- MD5: cbae89f0c3747575322dd219ad1cccc9
- SHA1: 71322777250ea6573554ea04538f1b2ae9b76b83
- SHA256: 842318dbe28483982f6a67fad66cc3d82c7eaea517d37a1e7ef4501a80f0b7e5

Doraemon (Japan).nes

- MD5: 94d9e4b9d094d00f0ca80fd1b4ff99b6
- SHA1: 2b6e2231a9d5e0fad2459d855d6c2a159c53ad58
- SHA256: b8680e8e6e99bdbbad92ee6e40b667fddc5a42fc39a1a75742472610071b4ac9

## Secrets

### Walk through the map of the third world

1. Before the **third world** begins (or its demo), hold **A + B + Select + Start + Up + Left** on controller 1 and **A + B + Down + Right** on controller 2.
2. Keep everything held until the world starts.
3. Now each direction on controller 2 takes you one screen further in the map of this world.
4. **A + B** on controller 2 leaves the world.

Confirmed: tried in the emulator.

## Technical details

Mapper 66, 8x16K PRG, 4x8K CHR. NMI $813C, RESET $8098, IRQ $8098.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 0 $8167, bank 2 $8167. Buttons in `$21`, `$1D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Test mode on two controllers

When the game starts, hold **A + B + Select + Start + Up + Left on controller 2** (`$1F` = $FA) and **A + B + Down + Right on controller 1** (controllers mixed up, see below) (`$1D` = $C5). This sets `$E0` = 1.

With it, the title goes to bank 4 $844E: each direction on controller 1 calls a routine of its own ($A619, $A63A, $A65D, $A688) and **A + B** alone calls $AF6F. It looks like a selection that you change with the D-pad and confirm with A + B. What it selects is not known.

### Other places with more than one button

- bank 4 $8342: `lda 1D; cmp #C5; bne 834C; lda #01; sta E0; ldx #7F; txs; lda DC` (A + B + Down + Right)

### Version: first release

Mapper 66, 8x16K PRG, 4x8K CHR. NMI $813C, RESET $8098, IRQ $8098.

The scan gives the same result as for the first ROM.


The addresses above the version sections are those of `Doraemon (Japan) (Rev 1).nes`.

### Read again in the code (26 December 2026)

**The controllers were mixed up above.** `$1F` = $FA is **controller 1** (A + B + Select + Start + Up + Left) and `$1D` = $C5 is **controller 2** (A + B + Down + Right).

**When:** the check stands at bank 4 $8328 and runs once when bank 4, the third world, is started: from bank 6 $8412 / $8CE0, or when its demo starts ($82AD). It is not on the title.

**What:** with `$E0` = 1, $844E looks at controller 2: the four directions move by one screen in a map of 8 x 8 screens (`$DF`, `$89`, `$8A`). A + B without a direction runs $AF6F and goes back to bank 6 ($8048).

Eight buttons with Up + Left and Down + Right are possible on a normal pad.

To test: start of the third world with the ten buttons held: `$E0` = 1. Then Right on controller 2: `$DF` changes and another screen is drawn.

Seen in MesenCE (26 December 2026): Rev 0, with the demo of the third world, which comes by itself about 2 and a half minutes after switching on. The ten buttons were pressed on the black screen just before it: `$E0` = 1. Right on controller 2: `$DF` from $0A to $0B and another screen of the map with other colours came. Pressed 12 frames earlier, Start still counted for the demo before it and the title came back. The start of the third world in a real game, A + B, and Rev 1 were not tried.
