# Nihonichi no Mei Kantoku (J)

Nihonichi no Mei Kantoku (Japan).nes

- MD5: d39b3f8dfa80183ce0ccd8835c0b53c2
- SHA1: e96699d7b11b45b39e8dc9c8dac9b4c02c1b8cdb
- SHA256: a75c8862ef6a54214abdb270c2ad351c84670f02bc0555554e11e7d295e5781a

## Secrets

### Special names for the manager

Enter one of these as your own name when you register a team:

| Name | What you get |
|---|---|
| **きんたろう** | all four abilities 998, but a bonus of only 1 point |
| **あるふぉんす** | 999 for the values of the team, and the largest possible sum of money |
| six times the same letter (for example **ああああああ**) | a bonus of only 40 points, as a punishment |

The normal abilities are 450 and 500, and the normal bonus is random, about 100.

きんたろう and the six equal letters: confirmed, the effect was seen in the emulator. あるふぉんす: not seen yet; it comes from the game's code, and works only after the bonus points have been given out.

Two more names, **おふじやん** (written お ふ し ゛ や ん) and **とーいず**, are checked later in the game, when a saved team is loaded. They copy one value of the team over another. What the player gains was not found out, and it was not tried.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $E3A1, RESET $E329, IRQ $E43B.

Status: **read in the code; tried in MesenCE.**

Buttons: `$F5` pressed. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- 9:$B3D8 looks at the name `$0300`: six equal letters give the bonus `$031A` = 28 (40); the list $B501 (C6 ED CF EA C2 2F) gives the bonus 1 and copies ten bytes from $B50D over the abilities `$0310`.
- 9:$B428, called at $8E96 after the bonus screen: the list $B507 (C0 E8 DB BF ED CC) sets the words `$0306`-`$030A` and `$030E`-`$0316` to 03E7 (999) and `$030C` to 7FFF.
- 15:$D2E9 tests あるふぉんす again in the saved name `$6BB7` (0:$819E, 3:$8DEF, 3:$8E3B, 10:$81BC).
- 0:$8731: the list $8F46 (C4 DB CB F4 E3 ED) always, the list $8F4C (D3 F9 C1 CC F4 2F) only when a remainder of `$6B8F` is 0: `$6BA3` / `$6BA4` go to `$6BA5` / `$6BA6`.
- Letters: C0 = あ and then in the usual order to EA = ろ, EB わ, EC を, ED ん, BF small ぉ, EE small ゃ, F4 ゛, F9 ー, 2F empty.

### Seen in MesenCE

The letters were written to `$0300` by hand after typing ああああああ. きんたろう: bonus 1, abilities 998. ああああああ typed: bonus 40. あるふぉんす: a normal bonus (109) and normal abilities on that screen.
