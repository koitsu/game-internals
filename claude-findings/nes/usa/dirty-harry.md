# Dirty Harry (U)

Dirty Harry (USA).nes

- MD5: f301556f3b5de29b67114e6f6d1fbcb8
- SHA1: 2b896f3e4091aa54f1169bc60fc88f18bdf1f6ff
- SHA256: a04b4737f1d5640fb50f3374099791b36b368cffb4649db50e8fab2cc7a8397f

## Secrets

### Passwords

After the title and the names of the makers a screen asks for a password. **Up** and **Down** change the letter, **Right** goes to the next one, **Start** begins.

| Password | What you get |
|---|---|
| **MISTY** | level 2 |
| **BIRD** and a space | level 3 |
| **CLYDE** | lives never run out |

Confirmed in the emulator for MISTY. The other two come from reading the game's code.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $F5BC, RESET $F68F, IRQ $F68E.

Status: **from code; one password was run in MesenCE.**

Pad routine: the controllers are read at bank 15 $F75E. Buttons in `$00`, `$0A`, `$0B`, `$05`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 15 $E513-$E55A compares the entry `$0625` with the words at $E47F: MISTY sets `$0526` to 1, BIRD to 2, CLYDE sets `$053A`, and $CCB2 then takes no life from `$06DC`. A fourth word, GUNNY, stands behind them, but nothing compares it.

Seen in MesenCE (26 December 2026): MISTY gave `$0526` = 1 and the game began at the water.
