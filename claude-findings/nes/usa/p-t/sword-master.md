# Sword Master (U)

Sword Master (USA).nes

- MD5: 28a3862845c33c970cbd9acab48aee66
- SHA1: 64639b5affc1ee0d940c6b9bf833d2432c3ef5a1
- SHA256: 04c6e6214c5457f07b8a99b00bac59e21322c60db221bf587c4bc32e7489c95b

## Secrets

### Start at a hidden last stage

1. On the title screen hold **Up + Select**.
2. Press **Start**.

You begin at a version of the last stage, a castle, with other enemies. The ordinary game never shows it.

Confirmed: tried in the emulator.

### Continue without limit

1. On the title screen hold **Down + Select**.
2. Press **Start**. Normally you have 5 continues; now they never run out.

Confirmed: tried in the emulator. (The setting was seen in memory; nobody used up five continues.)

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E100, RESET $E000, IRQ $E175.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$4B` held, controller 1 only. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- $F379 `and #$28; cmp #$28`: stage number 7 in `$06F4`, then `$06A3`.
- $F386 `and #$24; cmp #$24`: `$06F9` = $FF; $E9F3 then does not lower the continues `$06D4`.

The Japanese version uses controller 2 for the stage and has no code for the continues.

Seen in MesenCE: `$06A3` = 7 and the castle; `$06F9` = $FF.
