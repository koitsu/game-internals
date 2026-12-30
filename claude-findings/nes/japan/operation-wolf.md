# Operation Wolf (J)

Operation Wolf (Japan).nes

- MD5: 296ece5bdb5a664d559bee64f175f03c
- SHA1: 7b80dfee5bde45ef1020cce676760cc87140b1c2
- SHA256: a13d8e58028ed586b067287c63e90945189f149ba41d39859d11042973602c19

## Secrets

### See where you shot on the stage screen

1. On the title screen press **Up, Down, Right, Left, A, B, Down, Up**.
2. On the screen where you choose a stage, a small white mark flashes for a moment at the point you shot at.

After a wrong button start the code again.

It is a very small thing, probably left over from testing the light gun. In the stages themselves nothing changes.

Confirmed in the emulator with a normal controller. The light gun was not tried.

## Technical details

Mapper 33, 8x16K PRG, 16x8K CHR. NMI $C0A4, RESET $C000, IRQ $C200.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $FDC8. new `$F5`, held `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: a visible aim

On the title screen press **Up, Down, Right, Left, A, B, Down, Up** (bank 6 $809B, table $80B8). `$9B` = 1. The game then draws an extra sprite at the point of the shot (`$A4`, `$A5`; $84C3).
It is called from one place only ($83AF), when a stage is chosen. A wrong button starts the code over.

Seen in MesenCE (26 December 2026): the code sets `$9B` = 1. In a game played with the pad the picture is the same with and without it.

Seen in MesenCE (26 December 2026): on the stage screen, one white square was seen under the picture of the chosen stage right after A was pressed, and $84C8 ran once. Without the code there was none.
