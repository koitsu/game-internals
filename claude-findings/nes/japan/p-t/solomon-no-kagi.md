# Solomon no Kagi (J)

Solomon no Kagi (Japan).nes

- MD5: b6c457da0959a2c8d2abea0a6999a2bd
- SHA1: 1a1e09cbc2bfbf499b11741415a751bdfddaaebd
- SHA256: a8d1aad834b855a772c69ae061886d3958d3323567c931d53bc8810509c1e685

Solomon no Kagi (Japan) (Disk Writer).fds

- MD5: 0530e6cf36aac9e6c89dd7aa77c2dcb5
- SHA1: 16f74fc9e3c64e13e8c09ee43b02a36d90031b71
- SHA256: 79f1dd072833f067eebb193c6ae83b5f3ea1a1e3bee7872720acc50dbba10419

## Secrets

### Continue after Game Over

1. On the Game Over screen hold exactly **Up + A + B**.
2. You go on in the same room. If you were beyond room 40, you go back to room 40, or the continue is refused.

It is the same in both versions of the game (cartridge and disk) and in the [American version](../../usa/p-t/solomons-key.md).

Confirmed: tried in the emulator. (Both versions. The room and the end of the lives were set by hand. The rule for rooms beyond 40 was not tried here.)

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8000, RESET $8C00, IRQ $EAEA.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 0 $83AF. `$82`/`$83` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of Solomon's Key.

### Secret: continue

**On the Game Over screen hold exactly Up+A+B** ($CA13). You go on in the same room instead of returning to the title. Above room number 40
(`$0428`) you go back to 40, or the continue is refused if bit 3 of `$7C` is set ($CA47). It is the same as in the [American version](../../usa/p-t/solomons-key.md).

### Variation: Disk Writer

The game on disk. **The continue code is here too:** the Game Over screen compares the buttons (`$0402`) with exactly Up+A+B at $9A9B. The program is one file at $6000-$C87F.

Seen in MesenCE (26 December 2026): cartridge: `$0428` = 5 by hand and the life counter kept at 0 (`$0439`, `$043A`) until Game Over. With Up+A+B the game went on in ROOM 6 with 3 lives; without the buttons GAME OVER stayed. Disk version: the same result, with `$0426` = 5 and `$0437`, `$0438` kept at 0.
