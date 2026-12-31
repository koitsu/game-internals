# Flying Dragon - The Secret Scroll (U)

Flying Dragon - The Secret Scroll (USA).nes

- MD5: 750b82efb845f1486e25a87312063a3f
- SHA1: 0e053316e1d0d26cadbd0bbae69ab419536abdc6
- SHA256: 1ee8b34c26bf0036e139b1c9dac87a35e2754a8ead8ad283a85816330dcc1084

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C171, RESET $C118, IRQ $C118.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$0310` to `$0317`, one for each button: A, B, Select, Start, Up, Down, Left, Right.

Each button has its own variable with the last four readings, `$0310` (A) to `$0317` (Right); 03 means just pressed. A or B leaves the waiting pages, Select and Start are used on the title and for the pause. Bank 6 $9A42 (Select + Up, through $E203) only opens the status line. The Japanese and the American version (Hiryuu no Ken - Ougi no Sho, Flying Dragon) have the same code at the same places.
