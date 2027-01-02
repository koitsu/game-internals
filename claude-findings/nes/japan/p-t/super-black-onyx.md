# Super Black Onyx (J)

Super Black Onyx (Japan).nes

- MD5: d4374dd100c815fd17044de91748ba25
- SHA1: 0fb01f3a70886c868b1c0f7fdcefc28bd29e7a30
- SHA256: 74614b33a702f6ccf1beece1118bdd52d501980d109edefdf5d6bacf17cfa0ad

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C004, RESET $C000, IRQ $C003.

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 15 $FFD5. Held buttons in `$37`; $FFBD reads them and gives them back in X, so they are used directly after each call. Controller 2 is not read.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The comparison at bank 5 $9335 updates bytes on the screen. The places where the main bank reads the controller ($FFBD, called eleven times) were read: $C1CF keeps A, B and Select or Start for later, $C757, $FC4B, $FCA4 and $FCB7 wait for a button, $D2CA and $D645 are menus, and $DEC5, $E4D3, $E94E and $E9C6 belong to fights and lists. None of them looks for a list of buttons.
