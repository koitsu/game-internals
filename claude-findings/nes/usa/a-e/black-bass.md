# The Black Bass (U)

Black Bass, The (USA).nes

- MD5: a3958e6f69a5f71a8219fc57c41e62d6
- SHA1: ecc9fc8131a04fd36b49d659180ee50ace27c2ff
- SHA256: 5d41545ea3953706989b4f4ded3fd81954ce189b8b2a6111e7aab56b5fe90190

## Secrets

### Secret name HBMAX

1. Enter **HBMAX** as the name of the player. **Down** goes through the letters, **Right** goes to the next letter, **A** ends the name.

The name is accepted.

Confirmed: tried in the emulator.

### Full power throw with Start

1. Play with the name HBMAX.
2. When you throw the line, the power bar goes up and down. Normally you press **A** at the right moment. Press **Start** instead: the throw has full power at once.

Confirmed: tried in the emulator.

### See how close the line is to breaking

1. Play with the name HBMAX and hook a fish.
2. The number on the screen now shows the strain on the line, from 0.0 to 12.7. At **10.0** comes the warning sound; above 12.7 the line breaks. Holding **A** (pull in) raises it. Give line with **B**, or let go, before that.
3. The bar next to it shows how tired the fish is.

Before a fish bites, the number shows how attractive you move the lure (0.0 to 10.0).

Confirmed: tried in the emulator. The warning and the number before the bite come from reading the game's code.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $F6D0, RESET $F67A, IRQ $F67A.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: the controllers are read at bank 7 $F4D1. Buttons in `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret name: HBMAX

Enter the player name **HBMAX** (followed by a space). Bank 6 $AE5E compares the name `$0415` with the table $AE76 `48 42 4D 41 58 20` and sets `$9C` = 1.

With `$9C` set:
- bank 7 $C160 takes half of `$0411` and has $D25D draw it: a number that is not shown otherwise,
- bank 7 $CB83 lets **Start** (`$036F` bit 4) set `$03F1` to $40 and `$03F2` to 0; without the name Start does nothing there.

What the number stands for was not worked out.

Seen in MesenCE (26 December 2026): the name HBMAX is accepted (`$9C` = 1). Down goes through the letters, Right goes to the next letter, A ends the name. What the number shows during fishing was not looked at.

### Read again: what the name does

- **Throw** ($CB83): the power bar `$03F1` runs up to $40 and down again. A takes the value of the moment. With `$9C` set, Start puts $40 there ($CB92): the full power. Without the name Start does nothing.
- **Number** ($C160, only with a fish on the hook, `$040E` 2 or more): `$0411` is the strain on the line. It is added to all the time; at $C8 (200) a warning sound comes, and when it passes 255 `$040D` = 1: the line is lost. With the name, half of it is shown (`$03C7`, 0 to 127) in place of the usual number `$038A`. (Read in the American version; the Japanese one has the same code at other places.)

To test: name HBMAX (`$9C` = 1), throw with Start: `$03F1` = $40. With a fish on the hook: the number shown = `$0411` / 2.

Seen in MesenCE (26 December 2026): name HBMAX, beginner tournament, first throw: A starts the bar (`$03F1` = $13), then Start: `$03F1` = $40 and the line flew. With another name Start did nothing and the bar went on. No fish was hooked, so the number for the strain was not seen.

### Correction: how the number looks

It is drawn with a point before the last digit ($D2AF): 0.0 to 12.7. Before the bite $D25D shows `$03C7`, worked out from your last 32 moves (`$03A5`, $D337). In the fight the bar shows `$040B` / 2, how tired the fish is ($C16E).

Seen in MesenCE (26 December 2026): a hooked fish made by hand (`$03F3` = 2, `$03F7` = 0, `$03F6` = 0, `$0407` = 3, `$040E` = 1; the game's own routine $DBD4 did the rest), A held. With `$9C` = 1: `$0411` = $13, `$03C7` = 9, 0.9 on the screen; later $37, $1B and 2.7. With `$9C` = 0 the screen stayed at 0.0.

The Japanese game, [The Black Bass](../../japan/a-e/black-bass.md), does not have the name HBMAX: the letters are not in its program, also not with another letter table.
