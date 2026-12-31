# Megaman III (U)

Mega Man 3 (USA).nes

- MD5: 6c591b7228fd31cbe0bf49243c012095
- SHA1: 89bef00ad1c7beb94c072be644d715a233cb3a30
- SHA256: d50c957bd76c6af2c2684983e3f8d1a3904c38811cd8424a7dd1480f1d21caaa

## Secrets

### High jumps and safe pits with controller 2

These were test buttons of the developers. Hold them on **controller 2** during play:

| Hold on controller 2 | What happens |
|---|---|
| **Right** | Megaman jumps much higher, and falling into a pit does not kill him |
| **Up** | everything moves its pictures in slow motion; Megaman hardly walks |
| **Up + A** | the pictures stop completely; Megaman cannot walk |

**To get out of a pit:**

1. Hold **Right** on controller 2.
2. Also hold **A** on controller 1. Megaman shoots up out of the pit and bounces each time he falls back in.

Without A he does not die, but he stays below the screen.

Confirmed: tried in the emulator. The Japanese version, [Rockman 3](../../japan/p-t/rockman-3-dr-wily-no-saigo.md), has the same buttons.

No special password was found.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $C000, RESET $FE00, IRQ $C143.

Status: **from code; the test buttons were run in MesenCE.**

Pad routine: $C545. `$14` / `$15` controllers 1 and 2 new, `$16` / `$17` held.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: test buttons on controller 2

The developers' test buttons on the second controller were left switched on. Hold them during play:

| Hold on controller 2 | Effect | Code |
|---|---|---|
| **Right** | Megaman's **jumps are much higher**: the jump speed is $08.00 instead of $04.E5 | $CEAD |
| **Right** | **Falling into a pit does not kill him**. Once he is below the screen he is thrown back up with speed $0D.10. **Hold A on controller 1 as well**, or he stays down there | $F0BB |
| **Up** | **Animation runs at one eighth speed**, for Megaman, enemies and shots | $F14D |
| **Up + A** | **Animation stops completely** | $F159 |

Up changes only the picture steps. But whatever waits for an animation to finish is delayed with it, and that includes Megaman's first step.

Seen in MesenCE:

- With Right he jumps much higher.
- With Up the pictures change at one eighth of the speed, and he starts walking much later, so he hardly moves. With Up + A he does not walk at
  all while the buttons are held.
- He fell into a real pit, in the stage at the bottom centre of the stage select. Without Right he dies. With Right on controller 2 and A on controller 1 he shoots up out of the pit,
  over the top of the screen, and bounces again each time he falls back in. With Right alone he does not die, but he stays below the screen.
  The reason is the normal jump code ($D007): it ends any upward movement as soon as A is not held.

### Leftover: test switches that cannot be set

The game also looks at two bits of `$98`. No instruction writes that address by name, so it stays 0.

- Bit 1 acts as if Right on controller 2 were always held ($CB3D).
- Value 1 fills all energy bars ($CCE5). Nothing calls that routine by name.

### Passwords

A 6x6 grid with red and blue dots, checked at bank 1 $A765. No pattern is singled out: unused squares must be empty, exactly one of ten squares gives the
number of energy tanks, and the rest stand for beaten bosses.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| bank 12 $90B4 to $9300 | D-pad, A, Start | title and stage select |
| bank 1 $839B to $8477 | D-pad | weapon menu |
| $CA73 to $D920 | all | play |

### Reset

No button is read there.
