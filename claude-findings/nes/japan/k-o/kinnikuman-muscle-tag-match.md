# Kinnikuman - Muscle Tag Match (J)

Kinnikuman - Muscle Tag Match (Japan) (Rev 1).nes

- MD5: f8ef1982c695b6e3a24189ebe2d6b0e9
- SHA1: 5308dd9de227fc323ed5e73d0d9add47654c59fb
- SHA256: e9ccf00d75a2861d77be19b66a105c261340547b790ae00b9a910681b0a3cab3

Kinnikuman - Muscle Tag Match (Japan).nes

- MD5: 084c979431b142b9d95e0cb5c5cdb38e
- SHA1: 9288de5bbef4feff57b92e4828b6e47f283c3b74
- SHA256: 45485ef750d68f3498c02d2c317e36d80d1e2bde7bc32fbf545cb6d24cbbd0f3

## Secrets

### Choose the round

1. On the title screen choose the game for one player (**Select** changes it) and press **Start**.
2. On the screen where you choose your wrestlers, before you have chosen the last one, hold **B** on controller 1 and **A + B** on controller 2.
3. Press **Up** or **Down** on controller 2. Each press changes the round in which you begin. No number is shown.
4. Let go and choose your wrestlers.

Confirmed: tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $86B7, RESET $8000, IRQ $8753.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 0 $EA58. Buttons in `$F4`, `$FA`, `$F2`, `$FB`, `$F3`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Stage or round choice

In one scene (`$0324` set) hold **A + B on controller 2** and **B on controller 1**, then press **Up** or **Down on controller 2**: $C959 raises or lowers the number `$0325`, which counts the rounds or matches. So you can choose the round.

### Version: first release

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $86B0, RESET $8000, IRQ $874C.

The scan gives the same result as for the first ROM.


The addresses above the version sections are those of `Kinnikuman - Muscle Tag Match (Japan) (Rev 1).nes`.

### Read again in the code (26 December 2026)

**The screen:** the check $C932-$C96E is part of $C893, which the picture interrupt calls only while `$0322` is negative ($C6E4 to $C699). `$0322` = $FF is set at $C114, on the screen where the wrestlers are chosen after the title. `$0336` counts the wrestlers chosen; at 2 the routine ends before the check.

**The kind of game:** `$0324` must not be 0. It is $FF at power-on and Select on the title turns it over ($C7C0). With `$0324` not 0 only controller 1 chooses ($C893), so this is the game against the computer.

Held: `$FB` (controller 2) A and B, `$FA` (controller 1) B. Up or Down is a new press on controller 2 (`$F5` is the reading before). `$0325` starts at 1 and goes up by 1 after each won match ($C4CE); it chooses the opponents and their strength ($C1BF, $C4D6).

To test: choice of wrestlers with `$0324` = $FF, buttons as above, Up once: `$0325` = 2.

Seen in MesenCE (26 December 2026): one player game (`$0324` = $FF), choice of wrestlers (`$0322` = $FF), buttons as above, Up twice: `$0325` = 3. No match was played.

The American version (`$0325` too) has the same code at $C943.
