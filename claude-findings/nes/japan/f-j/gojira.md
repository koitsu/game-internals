# Gojira (J)

Gojira (Japan).nes

- MD5: 86b1efedce301d22b16147f690f52c66
- SHA1: 9892db2dbd68ac67a9160f76cdeb325b179732e0
- SHA256: 3adcf058b9f28857c5be192a5e248df4e07896ca49496452f95ba1b29c2c98f0

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C003, RESET $C000, IRQ $C006.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$00` new, `$04` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Two-button tests such as `$A0` at bank 3 `$AC8A` are diagonal moves on the map. Controller 2 is read into `$01`/`$05`, but `$C5BA` clears both every frame. A routine at `$F4BA` tests it (A: jumps to the routine `$D803` with the number in `$017E`; B: ends the loop by a flag in `$0418`; Up: adds 1 to `$0158`), so this is a leftover test function that cannot work.
