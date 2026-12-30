# Batman Returns (U)

Batman Returns (USA).nes

- MD5: d798e65d84dee16cf8b3f96aef555314
- SHA1: 76c681a8f09b44337229e3aa66848e4bfa913865
- SHA256: dc3fe07519d83de4d1a08d798d4493b1cfdbe3648af6cf5109ef20c7b87a74a3

## Secrets

### Cheat passwords

**\*** stands for the star symbol on the password screen. Do not type the spaces.

| Password | What you get |
|---|---|
| `3*11 91 3191 11` | no damage |
| `D*31 11 3191 11` | stage select with controller 2 |
| `5*31 91 3191 11` | both |

**Stage select:** during play press **Left** on controller 2 for the next stage or **Right** for the previous one. The stage starts at once.

These passwords have everything: both cheats, full energy and 3 spare energy bars.

| Area | Passwords |
|---|---|
| 1 | `9331 91 *1*1 41`, `9332 91 *1*1 51` |
| 2 | `9333 91 *1*1 61`, `9334 91 *1*1 71`, `9335 91 *1*1 81` |
| 3 | `9336 91 *1*1 91`, `9337 91 *1*1 !1`, `9338 91 *1*1 B1` |
| 4 | `9339 91 *1*1 X1`, `933! 91 *1*1 D1`, `933B 91 *1*1 Y1` |
| 5 | `933X 91 *1*1 Z1`, `933D 91 *1*1 *1` |
| 6 | `933Y 91 *1*1 11`, `933Z 91 *1*1 21` (the fight with the Penguin) |

Confirmed in the emulator: the first two passwords, `933Z 91 *1*1 21` and the stage select. That enemies really do no damage comes from reading the game's code. The other passwords were only checked with a copy of the game's password check.

### 9 batarangs

A new game gives you 5; 9 is the most you can have.

1. Wait for a story scene between two stages. They come after the first and the last stage of area 2 and after the last stage of area 3.
2. Hold **Start** on controller 1 and **A + B** on controller 2.
3. Press **Select** on controller 1 to skip the scene. You start the next stage with 9 batarangs.

Confirmed: tried in the emulator with one of the three scenes.

### Watch the ending again

1. On the last screen of the ending, THE END, hold **A + B + Left** on controller 2. The ending starts again.

Confirmed: tried in the emulator.

Small extras in the ending, on controller 1:

- On the last screen **A** makes the Penguin open his beak. **B** also changes his picture a little.
- Hold **Start** during the names of the makers: a small blue figure runs along the bottom.

Confirmed: tried in the emulator with one of the endings. In another ending the figures can be different.

## Technical details

Mapper 4, PRG 8x16K, CHR 32x8K. NMI $FC75, RESET $FBCC, IRQ $CF29.

Status: **from code; three passwords of secret 1, secret 2 and secret 3 were run in MesenCE.** The other passwords were only
checked against a Python copy of the game's decoder (`tools/batreturns_pw.py`).

Pad routine $C1DC-$C23E (two reads must agree): held `$F4`/`$F5`, new `$F6`/`$F7` (pad 1 / pad 2);
`$F2`/`$F3` are copies of the held values.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret 1: cheat passwords (no damage, stage select)

The password stores a flag byte, `$0107`. Two of its bits are never set by the game itself (every write
to `$0107` was checked), so only a password can turn them on:

- **bit $08, no damage** ($E197): the damage amount is replaced with 0.
- **bit $20, controller 2 stage select** ($CD13): during play, on controller 2:
  - **Left** = next stage, **Right** = previous stage. The stage restarts at once.
  - It steps through internal stage numbers `$3E` = 00-03, 07, 08, 0C-0F and wraps around (skip table $CD03).
    Numbers above 0F cannot be reached this way, except by a starting password.

Passwords (`*` = the star symbol; typed in groups 4-2-4-2):

| Password | Effect |
|---|---|
| `3*11 91 3191 11` | no damage |
| `D*31 11 3191 11` | controller 2 stage select |
| `5*31 91 3191 11` | both |

Seen in MesenCE:

- `3*11 91 3191 11` sets `$0107` to 09. I did not let an enemy hit Batman, so the no-damage effect itself is still from the code.
- `D*31 11 3191 11` sets `$0107` to 21, and Left on controller 2 goes from stage 1-1 to 1-2.
- `933Z 91 *1*1 21` (next table) starts the final fight with the Penguin in stage 6-2 with full energy, 3 spare bars and both
  cheats. Left on controller 2 goes round to stage 1-1.

These three start at the beginning with normal energy. The next table has both cheats plus full energy
and 3 spare energy bars. Areas are numbered from 1.

| Area | Passwords |
|---|---|
| 1 | `9331 91 *1*1 41`, `9332 91 *1*1 51` |
| 2 | `9333 91 *1*1 61`, `9334 91 *1*1 71`, `9335 91 *1*1 81` |
| 3 | `9336 91 *1*1 91`, `9337 91 *1*1 !1`, `9338 91 *1*1 B1` |
| 4 | `9339 91 *1*1 X1`, `933! 91 *1*1 D1`, `933B 91 *1*1 Y1` |
| 5 | `933X 91 *1*1 Z1`, `933D 91 *1*1 *1` |
| 6 | `933Y 91 *1*1 11`, `933Z 91 *1*1 21` |

#### Password format

Symbol values: `*`=0, `1`-`9`, `!`=10, `B`=11, `X`=12, `D`=13, `Y`=14, `Z`=15.
Key = `((p1 >> 1) & 6) + 1`, where p1 is the second symbol. Every other symbol = (field + key) & 15.
Fields in typed order: 11, 0, 10, 1 | 9, 2 | 8, 3, 7, 4 | 6, 5 (table $80C6).

| Field | Meaning |
|---|---|
| 0 | low 2 bits: spare energy bars `$010B`; high 2 bits: key |
| 1 | stage `$0103`, use 0-14 (area table $C74F, stage table $C75E) |
| 2, 3 | `$0104` low, high |
| 4, 5 | `$0105` low, high (also picks the ending, $F8F7) |
| 6 | (sum of fields 0-5) & 15 |
| 7, 8 | energy `$0106` low, high (new game: $28) |
| 9, 10 | flags `$0107` low, high |
| 11 | (sum of fields 7-10) & 15 |

Checked at bank 5 $80E6-$8143. A password with flag $10 (ending seen) is refused ($814D).

### Secret 2: refill the counted item to 9

**During a story scene between stages, hold Start on controller 1 and A+B on controller 2, then press
Select on controller 1 to skip the scene.** You start the next stage with 9 of the item counted by `$0141`
(a new game gives 5; 9 is the maximum).

```
94D6  lda $F2 / and #$10 / sta $00     ; pad 1 Start held
94DC  lda $F3 / and #$C0 / ora $00     ; pad 2 A+B held
94E2  cmp #$D0 / bne $94EB
94E6  lda #$09 / sta $0141
```

This runs once, as the scene ends. Select ($996A) ends it at a moment you choose; letting the scene
finish while holding the buttons should also work.
`$0141` is used up by the sub-weapon numbered 1 (`$015E`, bank 2 $8A86), the **batarangs**: in MesenCE
the status bar shows a bat-shaped blade and the number in `$0141` for it. It is only reset when a game starts ($802C), so the 9 is kept.
There are three such scenes (bank 5 $9409, $94EC, $9596). The stage code starts them after `$3E` = 02, 07
and 0D: the first and last stages of area 2 and the last stage of area 3.

Seen in MesenCE with a scene (Catwoman) started by hand: skipping it with the buttons held changes `$0141` from 5 to 9. Skipping it with Select
alone leaves 5.

### Secret 3: replay the ending

**On the last ending screen, hold A+B+Left on controller 2** ($F828): the ending starts again (`$0590`=0).

Seen in MesenCE with the ending started by hand: on THE END the three buttons bring back its first picture. Without them the screen stays.

Smaller extras in the ending, on controller 1:

- Last screen: A ($F9D4) and B ($F9FC) each trigger a character animation.
- Staff credits: holding Start shows or changes an animated figure ($FA0D), depending on which ending you got.

### Other checks

| Address | Check | Use |
|---|---|---|
| $C066, $C0E1 | Start, Select | skips the intro / demo |
| $C0A8, bank 5 $8191 | Start; Up, Down, A | title and START / PASSWORD menu |
| bank 5 $8239 | all | password entry |
| $C17E, bank 5 $996A | Select | skips story scenes |
| $F2B8 | Start | title sequence: jump to its end |
| $CEED | Start | pause |
| bank 2 $87AF | Select | next sub-weapon |
| bank 2 $8838, $8958, $8A3F | A+B; B+Down | special moves / item use |
| bank 5 $86F5 | Up, Down, A, B, Start | continue screen |

### Reset

Warm boot exists ($FC25): if `$010E | $010F` = $D3 (both are set to $D3 at power-on), `$0100-$010F` is kept.
That is the high score plus the password values, so after Reset the password screen ($8208) opens with your last
password already filled in. It is not a press-count trick.

Seen in MesenCE (26 December 2026): on THE END with the picture of the Penguin, A held opens the beak again and again; B held gives two other pictures with a small difference. During the names of the makers Start held showed a running blue figure ($FA21 ran); without Start there was none.
