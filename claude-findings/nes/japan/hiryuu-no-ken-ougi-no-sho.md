# Hiryuu no Ken - Ougi no Sho (J)

Hiryuu no Ken - Ougi no Sho (Japan).nes

- MD5: 839d660cb8dc528c146bdf37cf330f58
- SHA1: 0b8ea3b6b86de047efaf8ef2a4fe1ff02df794af
- SHA256: 7bd210bacb547257d60e964e4a92a01b4ecbefc232ccfe4c59f07ab788679483

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C171, RESET $C118, IRQ $C118.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$0310` to `$0317`, one for each button: A, B, Select, Start, Up, Down, Left, Right.

Each button has its own variable with the last four readings, `$0310` (A) to `$0317` (Right); 03 means just pressed. A or B leaves the waiting pages, Select and Start are used on the title and for the pause. Bank 6 $9A42 (Select + Up, through $E203) only opens the status line. The Japanese and the American version (Hiryuu no Ken - Ougi no Sho, Flying Dragon) have the same code at the same places.
