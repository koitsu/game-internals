# Chiki Chiki Machine Mou Race (J)

Chiki Chiki Machine Mou Race (Japan).nes

- MD5: c0c6a4cd71a351bd76ea882ddb659592
- SHA1: 6ded8d1176391b145868dde80359b396eb853378
- SHA256: fa03bbd9569211f08942cf8a03cc9c3e831fa1a984bd691c05cab7023f8d749d

## Secrets

### Test mode: start at the boss, refill energy, skip stages

What you get: the first stage starts right at its boss, and the pause gets three helpful functions.

1. On the title screen press **A, B, Right, Left, Right, Left, Down, Down, Up**.
2. Press **Start** and nothing else. One extra button spoils the code.
3. Choose a course and play. You begin in a cave with the boss.

While the game is **paused** you can now do this:

- Hold **Select** and press **Up**: all your hearts are filled.
- Hold **Select** and press **Right**: changes to the next weapon.
- Hold **A + B** and press **Start**: the stage is finished at once and the next one begins.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F869, RESET $F800, IRQ $E4AF.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $FD31. held `$44`/`$45`, new `$48`/`$49`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: test mode

On the title screen press **A, B, Right, Left, Right, Left, Down, Down, Up** (bank 1 $85EA, table $8616). One more press spoils it, so go on with Start.
This sets `$046A`, and you get:

| When | What |
|---|---|
| start of the game | `$0479` = 3: another starting course ($EC89) |
| **pause** + hold Select, press **Up** | full energy ($FDB6) |
| **pause** + hold Select, press **Right** | next weapon, four in turn ($FDC7) |
| hold **A+B** when you leave the pause with Start | the stage is finished at once ($FDE7, `$0462`) |

Seen in MesenCE (26 December 2026): the code is accepted on the title screen (`$046A` = 1). The pause functions were not tried.

Seen in MesenCE (26 December 2026): with the title code the first stage starts in the cave with the boss instead of on the wooden fence, as in the American version.

Seen in MesenCE (26 December 2026), in the pause of the boss fight after the title code: Select + Up filled the hearts from 2 to 3, Select + Right moved the weapon arrow, and A + B held with Start ended the fight and began the next one, a castle with another boss.
