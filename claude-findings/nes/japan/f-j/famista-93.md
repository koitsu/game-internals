# Famista '93 (J)

Famista '93 (Japan).nes

- MD5: 318176f01caced5e1004de1417721c5f
- SHA1: c92505c30d90bc9d24fe3312780a09a7eebb8ce6
- SHA256: fb3376c0444aae78ea3e26efbdc51b68f3873962f269fae0e5ceeae7cc20bfa7

## Secrets

### Hidden test menu

1. On the title screen press **Left 9 times and Right 3 times** on controller 1. The order does not matter.
2. Press **Start**. The screen TEST MENU opens. You have only about ten seconds for all this.

**Up** and **Down** choose a line, **Left** and **Right** change it, **A** opens it.

| Line | What it does |
|---|---|
| SOUND, VOICE | plays the sounds and voices |
| TEAM DATA, CHR GEN, STADIUM | shows teams, graphics and stadiums |
| WATCH ON | not known |
| MONITOR ON | shows and changes the memory during play. You need a controller in the expansion port. |
| PAUSE ON | **Select** freezes the game during play |
| STAFF | the makers |

Confirmed in the emulator: the menu opens. What the lines do comes from reading the game's code.

## Technical details

Mapper 210, 8x16K PRG, 16x8K CHR. NMI $FF4A, RESET $FEBF, IRQ $FEBF.

Status: **from code; run in MesenCE.**

Buttons: read in the title code. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 6 $9943: `$63` gets +1 and +$10 for the two buttons. Bank 7 $E78A compares it with $93. `$0111` = MONITOR, `$011A` = PAUSE. A second way in (A + B with Start) is switched off by a byte in the ROM.

Seen in MesenCE (26 December 2026): `$63` = $93 and the menu came.
