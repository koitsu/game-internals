# Famista '94 (J)

Famista '94 (Japan).nes

- MD5: 04a36ca5634451ba1bb741d17ec54dc5
- SHA1: b575c8a83cc2766f2cc841d21f5677e557ea9c48
- SHA256: db52a53cf55b901d04811060359170fc240a99d166b4124f93a4711d8147dc40

## Secrets

### Hidden test menu

1. On the title screen press **Left 9 times and Right 4 times** on controller 1. The order does not matter.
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

Mapper 210, 8x16K PRG, 16x8K CHR. NMI $FF5A, RESET $FECF, IRQ $FECF.

Status: **from code; run in MesenCE.**

Buttons: read in the title code. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 6 $99C7: `$63` gets +1 and +$10 for the two buttons. Bank 7 $E745 compares it with $94. `$0111` = MONITOR, `$011A` = PAUSE. A second way in (A + B with Start) is switched off by a byte in the ROM.

Seen in MesenCE (26 December 2026): `$63` = $94 and the menu came.
