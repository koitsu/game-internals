# Daiku no Gen San 2 - Akage no Dan no Gyakushuu (J)

Daiku no Gen-san 2 - Akage no Dan no Gyakushuu (Japan).nes

- MD5: 26beb7d75ba187c7672fe5a32780ee47
- SHA1: 3503be4f2202633bc94bf1cc6269da6f5bdc50b0
- SHA256: 616120712f8c509c8288f64b88f4ff3f2ac238d0cd6c506a0d9138cbf20d6fc9

## Secrets

### Stage select

1. Switch the console on.
2. On the very first screen press **Up, Right, Down, Left, Up, Right, Down, Left**. You have only about 1.5 seconds. In the test the first press came about 0.7 seconds after switching on.
3. Start a game. The stage select appears:
   - **A**: next stage
   - **B**: previous stage
   - **Start**: begin

One wrong button ends the attempt.

Confirmed: tried in the emulator.

## Technical details

Mapper 65, 16x16K PRG, 32x8K CHR. NMI $FB97, RESET $FF15, IRQ $FF8C.

Status: **from code; the stage select was run in MesenCE.**

Pad routine: the controllers are read at bank 15 $FDB4. `$39` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: stage select

**On the first screen after switching on, press Up, Right, Down, Left, Up, Right, Down, Left.**

The screen (bank 15 $C883) lasts 90 frames, about 1.5 seconds. The list is at $C8FA. One wrong button ends the attempt.

`$06D8` then has bit 6 set, and a stage select appears when you start a game ($DFBE):

- A: next stage, B: previous stage (`$0640`, 0-$0F)
- Start: begin

Seen in MesenCE: with the first press about 0.7 seconds after power-on the code is accepted. The screen then shows STAGE 1; three presses of A make it
STAGE 2B, and Start begins there.

### Leftover: empty tests

Bank 2 $AF92 and bank 15 $E25F test `$06D8` bit 5 and A+B, but both ways lead to the same place.
