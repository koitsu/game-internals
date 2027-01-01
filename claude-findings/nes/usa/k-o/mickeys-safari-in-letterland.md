# Mickey's Safari in Letterland (U)

Mickey's Safari in Letterland (USA).nes

- MD5: 19409edf48297c3aaba373fc5ba38240
- SHA1: 001b2772e2f6a060015743cd98365abe3f62f795
- SHA256: 108b45c686f7b00f9270cf751f319a53b41c771d359c4fb0ef794481169607a4

## Secrets

### The shelves with all letters

1. During a level press **Select**. You are back on the map.
2. Press **Select** on the map. Shelves with all 26 letters appear.
3. Move the ring with the D-pad. **A** plays the sound of the letter. **Start** (hold it for a moment), **B** (the same) and **A + B** play three other sounds.
4. **Select** goes back to the map.

The map does not tell you about this. The manual may explain it; we do not have it.

Confirmed: tried in the emulator. We saw that the sounds are started, but we did not listen to them.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E087, RESET $E000, IRQ $E084.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 7 $E439. Buttons in `$3D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The word that the script found is only a mark in the RAM: with it the game sees after Reset that it was already running.

### The shelves

Addresses as in the running game (bank 7 $DC70 is $9C70, bank 4 $B6C1 is $D6C1). $9C70: Select on the map (`$3D`, $20) returns $0E, the number of the next screen; the list of screens is at $9734 and number $0E is the shelves (loop $D6C1).

A: $D766, sound `$04C5` (0 to $19, the letter). Start: $D756, sound $1D. B: $D75E, sound $1A. A + B: $D74E, sound $1E, which other screens use too. Select: $D7B0.

Seen in MesenCE (31 December 2026): each of the four places ran once for its buttons and not without them, and Select led back to the map.
