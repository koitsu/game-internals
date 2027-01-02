# Karakuri Kengou Den Musashi Lord - Karakuribito Hashiru (J)

Karakuri Kengou Den Musashi Lord - Karakuribito Hashiru (Japan).nes

- MD5: 12b1b20df451c47badafedd38788dade
- SHA1: 2259d034de8c908c13798c960ad70a473974d3a1
- SHA256: 9b2ab8b7007cd779aba5c6367f2f91e2fba1f22e2b3eb581872e8c8da3f9f360

## Secrets

### A sound test that you cannot open

The program still has a sound test: **Up** and **Down** change a number, **A** plays the sound with this number, **B** stops it, and **Select** or **Start** leaves. We found no way to open it with buttons. It ran in the emulator only after we had changed the game itself.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F5A1, RESET $F3BF, IRQ $01FD.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 4 $8000. Held buttons in `$E6` (controller 1) and `$E7` (controller 2), new ones in `$E8`/`$E9`, new ones with a repeat in `$EA`/`$EB`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The variables in this line were wrong before (`$12`, `$10` and `$17` are used for other things too).

### The sound test

The texts of the game can contain commands. The command $FE $EE with a number below $0A calls a routine from the table at bank 7 $D311. Number 0 is $D3F7, the sound test: `$0614` is the number, Up and Down ($D3FE to $D41E) change it, A plays it ($D428), B stops the sound ($D421), Select or Start ends ($D45B).

The texts in banks 2 and 3 use the numbers 1 to 8, but never 0. So nothing calls it.

Seen in MesenCE (1 January 2027): the bytes at the start of the first text (bank 2 $80B0) were changed to $FE $EE $00. Up gave `$0614` = 1, and A called the sound routine $EE96 with 1; Down gave $FE, and A played that.

The other uses are ordinary: the menus (bank 7 $C8D3), the texts ($CC9F; `$0620` holds the buttons that may skip a text), Start and A (bank 6 $8470), and walking, jumping and fighting (bank 6 $86E0, $96B8 and $9A3B). Reset looks at no buttons.
