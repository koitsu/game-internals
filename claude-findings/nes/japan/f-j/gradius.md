# Gradius (J)

Gradius (Japan) (ArchiMENdes Hen).nes

- MD5: 8cf5ef5932a2a04571ba137630a95179
- SHA1: 9f16df84b775e58b50db1751132068b3b482524e
- SHA256: a86657f0233cfbc02578b7b3bdcb6d2661203b243442f7bb24bb814f24670a5f

Gradius (Japan).nes

- MD5: 7ffda698f95d794260eedda0a62659d4
- SHA1: daef341207b31fd0917bcfce23d36def913b6c86
- SHA256: cb2c51f8c8bb54e5aeaab20f102a3b5534256adf5339fe56ddab7799cec1be7e

## Secrets

### Power-ups

1. During play press **Start** to pause.
2. Press **Up, Up, Down, Down, Left, Right, Left, Right, B, A**.
3. Press **Start** to go on. You have a speed-up, missiles, two options and the shield.

Confirmed: tried in the emulator.

### Continue

1. While GAME OVER is on the screen (only 2 seconds), press **Down, Up, B, A, B, A, B, A, B, A**.
2. The game goes on with three lives and a score of 0.

Not tried yet in this version: the same code is in the game, and it works in the American version.

### Self-test of the cartridge

1. Hold **A + B** while you switch the console on or press **Reset**.
2. The screen says KONAMI ONE and GRADIUS ONE. Then the game starts normally.

Confirmed: tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $806A, RESET $8010, IRQ $80BD.

Status: **from code, compared with the American version; two of three secrets were run in MesenCE.**

Pad routine: the controllers are read at bank 0 $81CF. Buttons in `$05`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All 28 places named in the [American write-up](../../usa/f-j/gradius.md) are in this ROM too, so the secrets work in the same way.

Seen in MesenCE (26 December 2026), in the normal version: after the pause code the ship has the shield and `$3B` = $FF. With A + B held during Reset the screen says KONAMI ONE and GRADIUS ONE. The ArchiMENdes Hen version was not run.
