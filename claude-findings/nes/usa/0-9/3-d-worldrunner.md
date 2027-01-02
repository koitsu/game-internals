# 3-D WorldRunner (U)

3-D WorldRunner (USA).nes

- MD5: 22c70bc73dcb7dfb8c852a5949078150
- SHA1: d8cbf86a8921eb9050ce4c8acb3335291866b8fc
- SHA256: 13ccc64b677f9f32cf01ea79f514426b2b85b78a65561a6ee5605f02d757a969

## Secrets

### Play at double speed

1. Wait for the title screen, or press **Start** once to end the opening.
2. On the title screen press **B** exactly four times.
3. Hold **Up + Left** and press **Start**.

The things on the track should then move twice as far in every step.

Confirmed: tried in the emulator.

### Continue

After a game over, hold **A** on the title screen and press **Start**. You start in the world that you reached last. Without A you start in world 1.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $FFC0, RESET $FF00, IRQ $FEEC.

Status: **read in the code and tried in MesenCE.**

Pad routine: the controllers are read at bank 6 $896E. held `$25`, previous `$24`; presses are counted in `$27` (A), `$28` (B), `$2A` (Select), `$29` (Start).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret 1: play at double speed

On the title screen press **B four times**, then **hold Up+Left and press Start**.

The game then runs with `$E4` = 2 instead of 1 ($890B-$891B). In play this number is copied to `$70` ($CA6D), and it looks like the size of each step.
So objects should move twice as fast. B must have been pressed exactly 4 times, and Up and Left must both be held.

### Secret 2: continue

On the title screen after a game over, **hold A while you press Start**: you start in the world you reached last (`$EE` is kept, $88F6).
Without A you start in world 1.

### Other checks

Select switches the 3-D picture on (`$EF` = $FF) and off again ($88D7).

### Reset

$FF44 compares `$0102` with $35 on Reset. It decides how the program restarts (bank 5 or 6); no button is involved.

### Read again in the code (26 December 2026)

The first try in the emulator found `$E4` = $81 instead of $45. The only code that counts `$E4` up is the opening (bank 5 $801D to $8066, `$E4` + 1 in every frame for up to 5 x 256 frames). So **the test was still in the opening**, not on the title. Start leaves the opening ($8053); the title comes after that (bank 6 $8000).

What can be said from the code: $891B writes 2 to `$E4`, and the next line jumps to $8015, the start of the world. The value is only used at $CA6D: `ldx $E4`, then X goes to `$70` (0 when the picture is frozen by `$26`). `$70` is the number that is added to the distance of every object (bank 6 $A12F, $A14C, $A180 and about 20 more). So `$70` is the right place to look, not `$E4`.

Buttons: `$25` is shifted in with both bits of $4016, and $88D4 is called in the title loop ($80E9). `$28` counts the presses of B since the title began. `$E2` must not be 0: it is 1 on the title ($8011) and cleared by Start. In play the same routine makes the pause.

To test: title, B four times, hold Up + Left, Start; right after Start `$E4` = 2; in play `$70` = 2 while $CA79 runs (1 without the code). `$E4` is written nowhere else in the title and play program, so it should stay 2.

To test the continue: lose all lives in world 2 or later, title, A + Start: `$EE` stays at the number of the world minus 1.

Seen in MesenCE (26 December 2026): title, B four times (`$28` = 4), Up + Left held + Start: `$E4` = 2. The speed itself was measured only in the Japanese sister game JJ, where the same code gives `$70` = 2 instead of 1.

Seen in MesenCE (26 December 2026): on the title `$EE` was set to 3 by hand. A + Start: WORLD 4 - 1. Start alone: WORLD 1 - 1.

The Japanese version, [JJ](../../japan/f-j/jj.md), has both codes at the same addresses.
