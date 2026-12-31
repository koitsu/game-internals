# Rolling Thunder (J)

Rolling Thunder (Japan).nes

- MD5: 01660e969de3f909ad73480e35e8b18d
- SHA1: d1b8e05ee531c501fc747cfaac1d109812c530f5
- SHA256: 092becd2fb490dcda4406b9c65446623ba581fac37d141e2449ef30d4182886c

## Secrets

### 5 continues instead of 3

1. On the title screen hold **Up + B** on controller 1 and **Up + A** on controller 2.
2. Press **Start**.

Confirmed: tried in the emulator.

### Stage passwords

The 20 passwords are the same as in the Tengen version. You find them in [rolling-thunder-tengen.md](../../usa/p-t/rolling-thunder-tengen.md).

Confirmed: tried in the emulator.

## Technical details

Mapper 19, 8x16K PRG, 16x8K CHR. NMI $FA61, RESET $FE80, IRQ $DEAC.

Status: **from code; the 20 passwords were run in MesenCE, the continue code was not.**

Read again for this ROM: its program code is byte for byte the same as in the dump used before, so everything here applies. Only the graphics part has another size.

Pad routine: the controllers are read at bank 7 $F710. `$2E` new, `$22`/`$23` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: 5 continues

**On the title hold Up+B on controller 1 and Up+A on controller 2, and press Start** (bank 1 $8F53). You get 5 continues instead of 3
(`$05C5`).

### Passwords

The 20 passwords with seven digits are the same as in the Tengen version (table at bank 1 $93D3); see
[rolling-thunder-tengen.md](../../usa/p-t/rolling-thunder-tengen.md).

Seen in MesenCE: all 20 are accepted and start a stage. A made-up number (1234567) returns to the menu.

Seen in MesenCE (26 December 2026): with the buttons held, `$05C5` = 5. The normal value 3 comes from the code at $8F4E.
