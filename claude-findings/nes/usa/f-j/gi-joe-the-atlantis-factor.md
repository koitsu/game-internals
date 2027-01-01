# G.I. Joe - The Atlantis Factor (U)

G.I. Joe - The Atlantis Factor (USA).nes

- MD5: 2d3a603b580c41dd7a81a14b91f79267
- SHA1: f1e511789b5a9dc039bd79b853307432e68de5b0
- SHA256: 6a94c5741edc51ee199ca24c4f11768409784978c64d13d2ec4a9375d63274dc

## Secrets

### A test button that is switched off

The program still has a button combination of the makers: **Select + Left** finishes the area. It was meant for the game itself, not for the password screen, and is switched off in the cartridge.

Tried, but it did not work: it is blocked in the finished game (found by reading the code, not by a test).

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $F3C1, RESET $F336, IRQ $F9CF.

Status: **read in the code; the only code found is switched off.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game (enemies, levels) was not read line by line. No comparison with a special password was found, but the password routine itself was not read. Nothing was run.

Pad routine: the controllers are read at bank 7 $F9C2. Buttons in `$E6`, `$5A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The switched-off test button

Bank 6 $8382: `lda #$00; beq $8392` always jumps over the next check: `$5A` and $22 = $22 (Select + Left), which would set `$BB` = $21, the value for a finished area. With one of the three high bits of `$BB` set, bank 6 $8350 no longer lets the time or the energy run down.

The place is part of the game loop, not of the password screen. The other uses of `$5A`, `$5C`, `$E6` and `$E7` are menus, the map, the choice of the team (bank 6 $8F42) and the talks.
