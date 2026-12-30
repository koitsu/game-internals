# Pachio-kun 2 (J)

Pachio-kun 2 (Japan).nes

- MD5: af5cc03610ba63651d359378e70ce559
- SHA1: f603edbf6c6eebbb51c97522af1140e73b614bfa
- SHA256: 3f7c5dbc1e58d09543b87a591a1659c75c279565f466966022754c556c20610c

## Secrets

### Buttons for the makers

These need **Up and Down at the same time**. A normal controller cannot do that. Nothing has to be switched on first.

- **Up + Down**, and then **Select**, while you walk in the hall: almost all machines are taken out of use. You can no longer sit down at them.
- **B + Up + Down** at the machine of another customer, while you press A or B: another customer sits down there.
- **A + Up + Down** while you choose a machine: you play the special machine マホロシ (Mahoroshi) instead of the normal one.

Confirmed in the emulator. (The buttons were written into the memory there, because the emulator was used with a normal controller.)

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C000, RESET $FFB0, IRQ $0F00.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 15 $C09F. `$16` new, `$17` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Leftover: buttons for the makers

Three checks need Up and Down at the same time, which a normal pad does not allow:

| Where | Buttons | What it does |
|---|---|---|
| Bank 15 $E1B8 | Up+Down+Select | Takes almost all 32 machines of the parlour out of use: the first byte of their record (`$0400`) becomes 0, except where it is 2 or 3 |
| Bank 15 $EB7A | B+Up+Down | Puts another customer at the machine you have chosen (`$07E8`; $E293 tries four kinds of customer) |
| Bank 15 $EE58 | A+Up+Down | Takes you straight to the special machine マホロシ (Mahoroshi), the last of the 19 in the list at $CF54 (`$DA` = $12, then $CCBD) |

Nothing has to be switched on first, so a pad that can press both would work.

### Read again: exact buttons

- $E1B8: held `$17` exactly $2C.
- $EB7A: only B besides Up + Down, when you press A or B at the machine of a customer.
- $EE58: held exactly $8C while you choose a machine.

$E1B8 is only reached when Select is newly pressed while you walk in the hall ($E0B8).

Seen in MesenCE (26 December 2026), each time next to a run without the buttons:

- `$17` = $2C at $E1B8: pressing A at machine 8 did nothing any more; without it the game asked if you want to play there.
- `$17` = $4C at $EB7A (and `$07E8` = 8 by hand, for the machine of a customer): a man who otherwise walked past sat down at the machine.
- `$17` = $8C at $EE58: `$DA` = $12, and the machine マホロシ appeared.
