# Family Circuit (J)

Family Circuit (Japan).nes

- MD5: b881365401e79815c559a3c85ccad4ea
- SHA1: 981d2e078b3a82e0975d281b98eab118591ea97f
- SHA256: 4dfbb8ecda1e2b758cf470252a53a8fbd4990e0d433ca5b0a5aec2df777ec2c2

## Secrets

### Extra acceleration with A + B

1. Wait for the title with PUSH START BUTTON.
2. Hold **A** (A + B works too) and press **Start**.
3. Choose a race as usual.

While you hold **A** to drive, **B** now makes the car speed up more. In the normal game B is the brake. The car then uses twice as much fuel, and the rivals are not put in a random order.

The game also turns this on by itself when you have chosen your eight rivals from the list and press Start.

Partly confirmed: in the emulator the car went faster with A + B than in the normal game. The fuel, the rivals and the list come from reading the code.

## Technical details

Mapper 206, 8x16K PRG, 4x8K CHR. NMI $C111, RESET $C000, IRQ $C000.

Status: **read in the code; the start and the higher speed were seen in MesenCE.**

Buttons: `$10` A held, `$11` B held, `$14` Select new, `$15` Start new, `$18` directions, `$17` controller 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

7:$C275 tests `$15` = $10 (Start); $C2DF copies the held A and B (`$10`) to `$0261`. 6:$A0AE does it too, with 8 rivals chosen.

- 3:$A44E: with `$0261` set, B adds the acceleration `$034B` to the speed `$0340`/`$0341` a second time; otherwise the brake at $A46C.
- 3:$AB91: with A and B the fuel used (`$0309`-`$030B`) is doubled.
- 7:$E940: the 16 rivals at `$0780` are not shuffled.

### Leftover

3:$BB00 shows and changes values in the memory with controller 2 (`$17`). Nothing calls it.

### Test notes

Suzuka, free run, same buttons in both runs: 200 frames A gave speed `$0341` = $21 in both. Then A+B for 60 frames: $1C in the normal game, $26 with the mode on.
