# Famista '91 (J)

Famista '91 (Japan).nes

- MD5: 46d221c7f552e074b0e09db522f841a7
- SHA1: e854a24b280f83f4efec27408269c47675a80574
- SHA256: cc90d70a9f9a378f6bc32e26ae47beff454a551e0e412d6f70c73a2cd059b859

## Secrets

### Hidden test menu

1. On the title screen press **B 9 times and A once** on controller 1. The order does not matter.
2. Press **Start**. The screen TEST MENU opens. You have only about ten seconds for all this.

**Up** and **Down** choose a line, **Left** and **Right** change it, **A** opens it.

| Line | What it does |
|---|---|
| SOUND, VOICE | plays the sounds and voices |
| TEAM DATA, CHR GEN, STADIUM | shows teams, graphics and stadiums |
| PICTURE | shows pictures |
| MONITOR ON | shows and changes the memory during play. You need a controller in the expansion port. |
| PAUSE ON | **Select** freezes the game during play |
| STAFF | the makers |

Confirmed in the emulator: the menu opens. What the lines do comes from reading the game's code.

## Technical details

Mapper 210, 8x16K PRG, 16x8K CHR. NMI $FDAC, RESET $FD23, IRQ $FD23.

Status: **from code; run in MesenCE.**

Buttons: read in the title code. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 6 $920C: `$63` gets +1 and +$10 for the two buttons. Bank 7 $E64D compares it with $91. `$0111` = MONITOR, `$011A` = PAUSE.

Seen in MesenCE (26 December 2026): `$63` = $91 and the menu came.
