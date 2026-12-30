# Cycle Race - Road Man (J)

Cycle Race - Road Man (Japan).nes

- MD5: df86da06b59d6fdb9302b62f01fb3af3
- SHA1: 4b322c330aff41edec73aef0de15f3119063eefe
- SHA256: a1bb11c478fa1738f619cdd6790ced22df41cf039bcb2436df52f04a582795eb

## Secrets

### Choose the stage

You need two controllers.

1. Hold exactly **A + B** on **controller 2** while you switch the console on or press **Reset**.
2. Start a game and go on to the map of Japan (PUSH A BUTTON).
3. Press **Up** or **Down** on controller 1 to choose one of the 18 stages. The lit part of the map moves.
4. Press **A**.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $C006, IRQ $C00C.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$13`/`$14` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

$C574 calls bank 0 $BF96; $BFC4 `lda $14; cmp #$03` sets `$043D`. $D263 then lets Up and Down change the stage `$0287` (0 to 17).

Leftover: $C677, more test buttons on controller 2, has no caller.

Seen in MesenCE: Up twice and A gave STAGE 3 with the first team.
