# The Ren & Stimpy Show - Buckeroo$! (U)

Ren & Stimpy Show, The - Buckeroo$! (USA).nes

- MD5: f0a424ba69a540e5058e6cd6db277239
- SHA1: fb25137e48217a682c4d3c84389f283a823669f0
- SHA256: ffe2f4d7f78c7b9dd58dcc6f9420fdb99daa6733751ba3227f4eba9ecfa23533

## Secrets

### Hidden screen

1. As soon as the first text appears, press **Up** once, **Right** once, **Down** 9 times and **Left** 6 times, in any order. You have about four seconds.
2. By the code another picture is shown. Press **Up** there for the settings of the buttons.

Not confirmed: we did not get the exact number of presses in time.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C128, RESET $FFDB, IRQ $C1B3.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: `$0783` new, `$0435` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden screen

Bank 2 $9173-$919B counts Right, Left, Down and Up in `$0100`-`$0103`; needed 1, 9, 6, 1 (the order of the variables is `$0100` Up, `$0101` Down, `$0102` Left, `$0103` Right). Then `$0611` and `$B1` + 1.

In MesenCE (2026-12-26) the counters moved as described; the closest tries ended with 1, 8, 6, 1 and 1, 9, 5, 1.
