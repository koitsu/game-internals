# Roger Clemens' MVP Baseball (U)

Roger Clemens' MVP Baseball (USA) (Rev 1).nes

- MD5: 0659bb611d011adaac820e0d9b717450
- SHA1: 5333475666814b040666eba34e454ae77e27ce78
- SHA256: 3f09bfb2e5cb3a927d826852806cbd9a72e973d6bf99443ea951e2d37a987b40

Roger Clemens' MVP Baseball (USA).nes

- MD5: ca573260546b04843c778c436a2b68eb
- SHA1: 536021378546727076627d5a1bd4ed38b5e42723
- SHA256: ab17267398ef8348625a5e5ed92b7537fa6d2566ae862be39ef17a62edae89ef

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $CF3F, RESET $FF9E, IRQ $CF3E.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$07`, `$08`; the ones of the frame before in `$09`, `$0A`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
