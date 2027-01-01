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

Confirmed: all three were tried in the emulator. The values of あるふぉんす do not show on the screen for the bonus points; they are set when you have chosen the six teams and answered はい.

### Names that win the lottery

During the season you can buy a lottery ticket (たからくじ). Later the game shows your number and the winning number.

- With the name **おふじやん** (written お ふ し ゛ や ん) your number always wins.
- With the name **とーいず** it wins only at certain times, by the code when the number of games played can be divided by 7. This is so at the start of the season too.

The draw comes when you return to the season screen. あったりー appears, and a winning ticket gives 5000.

Confirmed: both names won in the emulator, とーいず before the first game. With the name あああ the same ticket lost. The names and the ticket were put into memory by hand. That とーいず does not win at other times comes from reading the code.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $E3A1, RESET $E329, IRQ $E43B.

Status: **read in the code; tried in MesenCE.**

Buttons: `$F5` pressed. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- 9:$B3D8 looks at the name `$0300`: six equal letters give the bonus `$031A` = 28 (40); the list $B501 (C6 ED CF EA C2 2F) gives the bonus 1 and copies ten bytes from $B50D over the abilities `$0310`.
- 9:$B428, called at $8E96 after the bonus screen: the list $B507 (C0 E8 DB BF ED CC) sets the words `$0306`-`$030A` and `$030E`-`$0316` to 03E7 (999) and `$030C` to 7FFF.
- 15:$D2E9 tests あるふぉんす again in the saved name `$6BB7` (0:$819E, 3:$8DEF, 3:$8E3B, 10:$81BC).
- 0:$8731: the list $8F46 (C4 DB CB F4 E3 ED) always, the list $8F4C (D3 F9 C1 CC F4 2F) only when a remainder of `$6B8F` is 0: `$6BA3` / `$6BA4` (your lottery number) go to `$6BA5` / `$6BA6` (the winning number). 0:$8E76 compares the two; if they are the same, $8EDA adds $1388 (5000) to `$6BC4`. The texts at 0:$AB57 are はずれだよーん, あなたのばんごう, とうせんばんごう and あたりー. The ticket is bought at 3:$8A61.
- Letters: C0 = あ and then in the usual order to EA = ろ, EB わ, EC を, ED ん, BF small ぉ, EE small ゃ, F4 ゛, F9 ー, 2F empty.

### Seen in MesenCE

The letters were written to `$0300` by hand after typing ああああああ. きんたろう: bonus 1, abilities 998. ああああああ typed: bonus 40. あるふぉんす: a normal bonus (109) and normal abilities on that screen.

Seen in MesenCE (31 December 2026): あるふぉんす was written to `$0300` by hand. After the six teams were chosen, `$0306` and `$0310` were 03E7 (999) and `$030C` was 7FFF.

Seen in MesenCE (31 December 2026): ticket `$6BA3` = 2A by hand (number 0042), just before the season screen. おふじやん: $8D62 ran, winning number 0042, あったりー, `$6BC4` / `$6BC5` 157C to 2904 (+5000). とーいず with `$6B8F` = 0: $8D53 and $8D62 ran, +5000. あああ: another winning number, no money, $8EDA did not run.
