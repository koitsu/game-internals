# Rockman 6 - Shijou Saidai no Tatakai!! (J)

Rockman 6 - Shijou Saidai no Tatakai!! (Japan).nes

- MD5: d9a4eed8b3c13a6bd74b2e9d20385afb
- SHA1: a1457985695066da2e3748eabaeb86e1adf78311
- SHA256: d603894fa78e4d511c1b9dedf2f74a65221260edf78a4e97da37aed102293a70

## Secrets

No secret that you can use was found. STAGE SELECT is a line of the ordinary menu after game over. There is also a test menu of the makers inside the game, but nothing opens it.

The rest of the game was only checked by a script, and nothing was tried in the emulator.

## Technical details

Mapper 4, 32x16K PRG, no CHR ROM. NMI $C000, RESET $FF70, IRQ $C14C.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. The passwords were not read for special ones. Nothing was run.

Pad routine: the controllers are read at bank 31 $C723. Buttons in `$11`, `$42`, `$40`, `$05B1`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Test menu that is never called

The same as in the American version: menu at bank 20 $A005, picture viewer $A064, colour editor $A2FA (it wants B on controller 2, `$43`). Nothing in the game calls them.

### Other button tests

Held buttons are in `$40`, new ones in `$42`; controller 2 is in `$41` and `$43`, and only the test menu uses it. `$05B1`, which the script took for buttons, belongs to the moving objects.
