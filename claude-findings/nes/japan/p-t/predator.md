# Predator (J)

Predator (Japan).nes

- MD5: c63a89731ca1f4e93050c0770069b868
- SHA1: 2abbb64955adc3492c0727082029c4897edaee74
- SHA256: 5830bb88a23f958b7d167f7171b6de0ff52dea569f60356c93dc668c9202f82f

## Secrets

### Skip a "big mode" stage

For this and the next secret you must hold opposite directions at the same time. A normal controller is made to prevent that. A worn controller, or one with separate direction buttons, can do it.

1. While the screen BIG MODE is shown, hold exactly **Up + Down + A** until it ends.
2. The stage counts as won, and the next normal stage begins. The game starts with BIG MODE 1, so you can try it at once.

Confirmed: tried in the emulator.

### Skip a normal stage

1. During a normal stage hold **Left + Right**.
2. Also press **A** for the stage's first exit, or **B** for its second exit. Not both.

Not tried yet in this version: the same code is in the game, and it works in the American version.

### Give up a life

1. Press **Start** to pause.
2. Press **A** or **B**. You lose a life.

Not tried yet in this version: the same code is in the game, and it works in the American version.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C640, RESET $C000, IRQ $FEFE.

Status: **from code, compared with the American version, and run in MesenCE.**

Pad routine: the controllers are read at bank 7 $F41D. Buttons in `$8D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bank 7 $C41A: `$8D` = $31 sets `$0505` to $80. $C364-$C37E: A or B chooses the exit. $C5A2-$C5B8: A or B in the pause empties the health `$0C`. See the [American version](../../usa/p-t/predator.md).

Seen in MesenCE (26 December 2026): with the three buttons held, the first normal stage began after BIG MODE 1.
