# Swamp Thing (U)

Swamp Thing (USA).nes

- MD5: 73658f053af1dc829531ed33812e6dca
- SHA1: 6a1eedc2d84c98b5d6b958ead987365851bf99d9
- SHA256: 2dd114e969770d4dd0581caf1d98037c87f5e6a6fc9eed893dff7dfbf121e962

## Secrets

### Two names in the pause

They are probably names of people close to the makers. Nothing else was seen to happen.

1. Pause the game.
2. Hold **A + Select + Left**: the name ALISON appears at the top of the screen.
3. Hold **A + Select + Right**: the name BRITTANY appears.

Confirmed: tried in the emulator.

The rest of the game was only checked by a script, so other secrets may have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C109, RESET $FFF1, IRQ $C15C.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $C3BA. Buttons in `$0372`, `$23`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Test functions in the pause

While the game is paused hold **A + Select + Left** ($A2) or **A + Select + Right** ($A1): the game draws a word on the screen. With `$06F8` set it goes on to $E515. These are the makers' tools; what they do was not worked out.

Seen in MesenCE (26 December 2026): in the pause, A + Select + Left writes the name **ALISON** at the top of the screen and A + Select + Right writes **BRITTANY**. They are probably names of people close to the makers (a guess). Nothing else was noticed; `$06F8` stayed 0.

### Other places with more than one button

- bank 7 $FD0B: `lda 0372; cmp #A2; bne FD15; jsr F330; lda 0372; cmp #A1; bne FD1F; jsr F366` (A + Select + Left)
- bank 7 $FD15: `lda 0372; cmp #A1; bne FD1F; jsr F366; lda #00; sta 4015; pla; pla` (A + Select + Right)

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; see above.
