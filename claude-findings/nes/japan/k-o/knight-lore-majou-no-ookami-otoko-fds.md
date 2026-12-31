# Knight Lore - Majou no Ookami Otoko (J) (disk)

Knight Lore - Majou no Ookami Otoko (Japan).fds

- MD5: 8f72ff90d8a70c7e94602e6979f463e5
- SHA1: f672554a637497098368f7e7397174574e6e6628
- SHA256: 6e1f9ab3e6affae8e6219b4edd7db34e9792028f7a095be98952815ebbe54431

## Secrets

### Finish the items without bringing them

This is a test function that was left in. While you play, hold **A + B + Left + Right** on controller 1 and press **Right** on controller 2.
Each press counts as one item brought to its place, up to all 10. The number on the screen goes up by one.

Left and Right cannot be held together on a normal controller, so this needs a controller without a cross (or an emulator).

## Technical details

Status: **read in the code and tried in MesenCE.**

The disk system BIOS reads the controllers; `$B241` copies `$F7` and `$F8` into `$34` and `$35` with the bits in reverse order. In `$34` and `$35`: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Test function

- `$72A9`, called from the main loop at `$6813`: `$34` (controller 1 held) must be `$C3`; bit 7 of `$35` (controller 2, Right) must be set, and clear in `$30` (the frame before). Then `$7C` + 1 and `$B9` = `$80` (draw the number again).
- `$7C` is the number of items delivered. The normal place is `$8881`. The value picks the next wanted item from a list at (`$16`); many routines stop at `$0A`.
- MesenCE: one press changed `$7C` from 0 to 1, ten presses made it `$0A`. How the stage goes on after that was not played.
