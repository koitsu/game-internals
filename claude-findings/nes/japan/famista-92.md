# Famista '92 (J)

Famista '92 (Japan).nes

- MD5: 887d811d4f04308a5818c26d20de5556
- SHA1: fdacae25b100e673ff48d401e54d8fe63ca3175b
- SHA256: 287a34e2d8aa9857f7ad81de66fa14d7083cec6270fa304daaa1be43aae9acd1

## Secrets

### Hidden test menu

1. On the title screen press **Left 9 times and Right 2 times** on controller 1. The order does not matter.
2. Press **Start**. The screen TEST MENU opens. You have only about ten seconds for all this.

**Up** and **Down** choose a line, **Left** and **Right** change it, **A** opens it.

| Line | What it does |
|---|---|
| SOUND, VOICE | plays the sounds and voices |
| TEAM DATA, CHR GEN, STADIUM | shows teams, graphics and stadiums |
| MONITOR ON | shows and changes the memory during play. You need a controller in the expansion port. |
| PAUSE ON | **Select** freezes the game during play |
| STAFF | the makers |

Confirmed in the emulator: the menu opens. What the lines do comes from reading the game's code.

## Technical details

Mapper 210, 8x16K PRG, 16x8K CHR. NMI $FF59, RESET $FECE, IRQ $FECE.

Status: **from code; run in MesenCE.**

Buttons: read in the title code. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 6 $9629: `$63` gets +1 and +$10 for the two buttons. Bank 7 $E74F compares it with $92. `$0111` = MONITOR, `$011A` = PAUSE. A second way in (A + B with Start) is switched off by a byte in the ROM.

Seen in MesenCE (26 December 2026): `$63` = $92 and the menu came.
