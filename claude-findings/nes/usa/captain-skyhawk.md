# Captain Skyhawk (U)

Captain Skyhawk (USA).nes

- MD5: cf81144e786a76fc7f97de70ff7a0891
- SHA1: bd1e8c82682e0c861248ffdf4c8c1f761033e572
- SHA256: d7b2ff8dade08096d5b4165fdab59d01e7c881ece14af84445270f983167c433

Captain Skyhawk (USA) (Rev 1).nes

- MD5: 7fe505f45c3a88709c69f447f482f5b5
- SHA1: bd47f7f5f98fe2c1b92b82f89248969ea89f1bc1
- SHA256: 8c56509718045d6d5a70b35d2530748a42a418d35f6e8236acd3282bf5349248

## Secrets

The secrets are different in the two versions of the game.

### Six lives and the best laser (Rev 1)

1. On the picture with MILTON BRADLEY PRESENTS press **Start**. A second title with only CAPTAIN SKYHAWK comes.
2. There press **Select** once. This makes the game listen from the beginning.
3. Press **Up, Down, Left, Left, Right, Right** on controller 1. All six are needed.
4. Press **Start**. You begin with 6 lives and the best laser.

Confirmed: tried in the emulator.

### Ten lives and better weapons (first release)

1. On the picture with MILTON BRADLEY PRESENTS press **Start**. On the second title (only CAPTAIN SKYHAWK) hold **Down** on controller 1.
2. With Down still held, leave the title with **A**, not with Start. Keep both held until the game begins.
3. You begin with 10 lives, the best laser and more weapons.

Confirmed: tried in the emulator.

### Skip a part of a mission (first release)

1. While you fly, hold **B + Up** on controller 2, and no other button on it.
2. The game takes the part of the mission as finished.

Confirmed: tried in the emulator.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $FFF9, RESET $FFEE, IRQ $FFF9.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 6 $86C9. held `$1A` (pad 1) / `$1C` (pad 2), new `$1B` / `$1D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The secrets are different in the two versions.

### Version: Rev 1

On the title screen press **Up, Down, Left, Left, Right** (bank 1 $9778, table $D608). You get:

- `$02` = 6 lives,
- (wrong, see below) **protection that never ends**: `$0C` is the timer of the short protection after a start, and with the value $FE it is never counted down ($93D5, $843B, $92DB).
  So you should be **invincible**.

A sixth entry (Right) is in the table but not needed. (Wrong, it is needed; see below.)

Tried in MesenCE on Rev 1: the code was entered on the title screen with PRESS START, without effect (`$02` = 5 and `$0C` = 0, as without it). So the right moment is still unknown.

### Version: first release

- **Hold A+Down on controller 1** when the game starts from the title ($95DF): `$02` = 10 lives, `$14` = 4 (the laser at its best level), and the values in `$0D`, `$11`, `$12`, `$13` (weapons or stock) are raised as well.
- **Hold B+Up on controller 2** during the game: the current part of the mission is taken as finished ($940D: `$83` = 1; $97A3; bank 4 $9F49 and $A353: `$48` = 2). In other words, a **stage skip** for testing.

Rev 1 uses the memory of controller 2 (`$1C`) for its own messages, and these checks are gone.

### Read again in the code (26 December 2026)

**Why the earlier try on Rev 1 failed:** the code has **six** presses, not five. Bank 1 $9778 does `ldy $BC` / compare with $D608,y / `inc $BC` / `cpy #5`: the code is accepted when the entry with number 5, the last Right, is right. So the entry called "not needed" above is needed. `$BC` need not be 0 when the title appears; any wrong button sets it to 0, therefore Select first.

**It does not make you invincible.** The accepted code sets `$0C` = $FE on the title only as a mark. At the start of the game $95E0-$95EF reads the mark, gives `$02` = 6 and `$14` = 4 (laser), and then clears `$0C`.

**First release:** $95DF compares the held buttons `$1A` with $84 exactly, that is A + Down without Start, when the title is left. Leaving with Start gives $94 or $14, and nothing happens. Values: `$02` = 10, `$11` = `$12` = 4, `$13` = 12, `$14` = 4, `$0D` = 20.

**Controller 2:** `$1C` must be exactly $48, with `$47` = 0 and `$92` = 0 ($940D).

To test, Rev 1: title, Select, Up, Down, Left, Left, Right, Right: `$0C` = $FE; Start: `$02` = 6, `$14` = 4. First release: Down held, A on the title: `$02` = 10, `$14` = 4. In flight B + Up on controller 2: `$83` = 1, later `$48` = 2.

Seen in MesenCE (26 December 2026): both codes on the second title picture, 80 frames after a Start on the first. Rev 1: `$0C` = $FE, then `$02` = 6, `$14` = 4. First release: Down held, A: `$02` = 10, `$14` = 4. On the first picture (MILTON BRADLEY PRESENTS) both do nothing.

Seen in MesenCE (26 December 2026): first release, first flight: B + Up on controller 2: `$83` = 1. The plane flew off and DESTROY ENEMY FIGHTER PLANES, the next part, began. Without the buttons the same flight went on.
