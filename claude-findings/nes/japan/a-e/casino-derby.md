# Casino Derby (J)

Casino Derby (Japan).nes

- MD5: 7f26fdf5c05459f204e89a865e047438
- SHA1: 0a4f206eef8f5e31508547af2ea349c952fb4a5f
- SHA256: 72e3c0bfc743849a11bfbdabda5c54aa910a18b035f715b8f08e25a0b72bb027

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $FCD0, RESET $FFD0, IRQ $FF0C.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$10`/`$12` held, `$11`/`$13` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All button uses that were found are ordinary. The password check was not read for special words. `$16`/`$17` hold the buttons of a device in the expansion port, apparently for several players ($CADA).
