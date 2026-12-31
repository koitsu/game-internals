# Bucky O'Hare (J)

Bucky O'Hare (Japan).nes

- MD5: 41319064a259be02c48cd15af00060a1
- SHA1: c817a5cdbfd385d25ab84035e7756da0f1bb298c
- SHA256: 14614dbea37ccd84ff0ae859af62f69be50166c183cb0aae8d7d13cfd1751048

## Secrets

### Play in hard mode

Every hit kills you at once.

1. Go to the password screen.
2. Enter **HARD!**
3. The opening story plays, and the new game is in hard mode.

This is the same as in the [American version](../../usa/a-e/bucky-ohare.md).

Confirmed: tried in the emulator.

### Other secrets

No secret button code was found in the parts of the code that check the buttons.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FB86, RESET $FB3B, IRQ $D32C.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $FD1F. new `$F5`, held `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: password HARD!

Enter the password **HARD!** (bank 2 $BEC2, compared with $BFB6). You go back to the opening. The new game is in **hard mode** (`$3B` = 1):
every hit does $80 damage, more than any life bar ($84FF), so one hit kills. This is the same as in the [American version](../../usa/a-e/bucky-ohare.md).

### Result: no secret button codes

There is no table of buttons and no counter of correct presses. The other passwords are checked with a pattern of bits ($BED6).

Seen in MesenCE (26 December 2026): HARD! sets `$3B` to 1 and the opening story plays; the game after it is in hard mode. An enemy touched Bucky: the damage was $80, the life `$05A0` went from $14 to 0 and he died. Without the password the same routine gave 1 damage.
