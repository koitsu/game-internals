# Takeshi no Sengoku Fuuunji (J)

Takeshi no Sengoku Fuuunji (Japan).nes

- MD5: a74121b959741aefdb1a2b222c2f3c82
- SHA1: ba2eda7f8843b0c16a8b6f637a7c72694b9991e9
- SHA256: e52d7964ecbf1ec72ef0ed2bab9ba12cc4c3632541357e8b9b4ca46c79512f59

## Secrets

None found. On some screens the game asks for **A + Left** together; what it does was not worked out.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 33, 8x16K PRG, 16x8K CHR. NMI $FDB9, RESET $FD1C, IRQ $FFCE.

Status: **from code.** Nothing was run.

Pad routine: the controllers are read at bank 6 $8253, bank 6 $BF3A. Buttons in `$57`, `$58`, `$50`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A + Left calls $FA1C on some screens.
