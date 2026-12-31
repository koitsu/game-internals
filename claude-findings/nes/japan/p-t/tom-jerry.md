# Tom & Jerry (J)

Tom & Jerry (Japan).nes

- MD5: c340a450a81a1ae0d594385ade59b771
- SHA1: 6ffcc1a465600f07cff9b6199829108a9aa9381f
- SHA256: 7cda65ee1e42c2aeb143c6c79701e983417dd9f7198e0c9875eda29bbe6eaa0a

## Secrets

### Endless lives

1. On the title screen press **Right, Right, Up, Left, Up, Right, Down, B, A, Select**. A sound plays.
2. Press **Start** and play. In the game **99** stands in place of the number of lives, and you never lose one.

After a wrong button start the code again.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $07FD, RESET $E034, IRQ $07FA.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $E293. new `$2B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: endless lives

On the title screen press **Right, Right, Up, Left, Up, Right, Down, B, A, Select** (bank 1 $84F4, table $A527). A sound plays and `$015A` = $FF. What you get:

- losing a life no longer takes one away ($F0DC: `dec $04A2` is skipped), so you have **endless lives**,
- two fixed tiles, 99, are drawn in place of the number of lives ($8194).

One wrong button starts the code over.

Seen in MesenCE (26 December 2026): with the code `$015A` = $FF, the game shows LIVES 99, and after losing a life `$04A2` was still 5. Without the code it went from 5 to 4. (`$0478`-`$047A`, the hearts on the screen, had been set to 0 by hand in both runs.) The sound was not checked.
