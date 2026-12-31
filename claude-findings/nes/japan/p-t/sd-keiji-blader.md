# SD Keiji - Blader (J)

SD Keiji - Blader (Japan).nes

- MD5: 36aeedfe175357ddb1149d3b5a74ece1
- SHA1: 3edcceca6be6681238e79b315c7ec94b66918fba
- SHA256: 9aeeb899da64c4211bcc0de25b9ae8a5fbcc21fe9a89946c394128e63f6dd3cb

## Secrets

All of these start with controller 2, held while you switch the game on (or press Reset).

### Test of the cartridge

Hold **A + B + Up** on controller 2. A green screen says that the program and the character data are OK. After about 4 seconds the game goes on to the title.

### Start at level 56 with almost a million in money

1. Hold **A + B + Up** on controller 2 for the test screen above.
2. While the test screen is still there, change to **A + B + Left** on controller 2 and hold them until the title comes.
3. Start a new game. Your hero begins at level 56 instead of level 1, with almost the highest amount of money.

### See the end credits

The same, but change to **A + B + Right**. The cast of the ending comes instead of the title.

### Test of the save memory

Hold **Up + Down + Left + Right** together on controller 2 (not possible on a normal controller). The test screen comes and waits. **A** on controller 1 then tests the save memory.
On our try it said "error"; **B** then writes test values into it. Do not do this on a cartridge with saved games.

## Technical details

Mapper 82, 8x16K PRG, 16x8K CHR. NMI $FCC1, RESET $FDDF, IRQ $FDDE.

Status: **read in the code and tried in MesenCE** (level, credits and both test screens; the money and the B button of the memory test are from code only).

The controllers are read at bank 3 `$B860`: `$B5` controller 1, `$B6` controller 2, `$B7` expansion port (all held). Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Controller 2 at the start

- `$BC92` (bank 5) runs once before the title. `$BC95`: `$B6` (held on controller 2) = `$C8` (A + B + Up) goes to `$BCA6`, `$0F` (all four directions) to `$BC9F`.
- `$BCBE` adds up the program and compares the sum with `$FFEC`/`$FFED`, and does the same kind of check for the pictures. Texts at `$BE33`.
- `$BCA9` waits 255 frames. Then `$B6` = `$C1` (A + B + Right) jumps to `$BAC6`, the end credits (the normal ending goes there from `$BBB4` in bank 3); `$C2` (A + B + Left) is stored in `$B9`.
- Bank 3 `$B40A`, at the end of the values for a new hero: when `$B9` is not 0, level `$031A` = `$38` (56; normally 1), `$032E` and `$032F` = `$3F`, `$032A` = `$0F` (the highest byte of the money, limit 999,999 at bank 1 `$BE4B`), `$0348` = 1. What `$032E`, `$032F` and `$0348` are was not looked up.
- `$BE50`: A tests the bytes `$55`, `$AA`, `$5A` at `$6001`, `$6801`, `$7001`; after an error B writes them there (`$BED3`).
- MesenCE: `$031A` was `$38` after a new game with the code and `$01` without.
