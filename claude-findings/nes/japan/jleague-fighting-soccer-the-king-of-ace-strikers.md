# J.League Fighting Soccer - The King of Ace Strikers (J)

J.League Fighting Soccer - The King of Ace Strikers (Japan).nes

- MD5: 5a2b3041fc6710eac58d742012355c75
- SHA1: 66f0e0bd6402501b76c4ab3f3eee91dbbff1eb7c
- SHA256: 0025831795b8fbd28960535f9798be410d68fd629d1131e9b8b05084ab99c386

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

Parts of a test mode of the makers are still in the game, but they cannot be used.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C103, RESET $FFD0, IRQ $C106.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$00`/`$02` new, `$01`/`$03` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.

### Leftover

A routine at bank 5 $AAF8 jumps to another screen with each button of both controllers. No call was found.
