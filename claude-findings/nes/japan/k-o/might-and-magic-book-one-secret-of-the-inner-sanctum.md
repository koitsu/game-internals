# Might and Magic - Book One - Secret of the Inner Sanctum (J)

Might and Magic - Book One - Secret of the Inner Sanctum (Japan).nes

- MD5: 46bcc05517ee60ba1fd555ef9ee2bd24
- SHA1: d7efd7d8d52d9197e8e7f6d583df5dad244f1ed6
- SHA256: fd6e62d044ce9f5e7e789ffac3e89bdc92c3e21f0acb991e4bdfa6d3ab360458

## Secrets

### Erase the saved game

**Warning: this destroys the saved game on the cartridge.**

1. On **controller 2** hold **A + B + Down** and switch the console on or press **Reset**.
2. Keep holding **A + B** and let go of Down.
3. Still holding **A + B**, press **Up, Right, Up, Left**, one at a time.

Not tried in this version. It works in the American version, and the code is the same.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $FFEF, RESET $FF70, IRQ $DF04.

Status: **from code.** Nothing was run.

Buttons: `$0200` controller 1, `$0202` controller 2, held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Erase

$EDB3: `$0202` is compared with $C4, then with C8 C1 C8 C2 (table $EDD2). `$6003` = 0 at the end. A test key at $E7A6 is switched off.

The American version is [here](../../usa/k-o/might-and-magic-secret-of-the-inner-sanctum.md).
