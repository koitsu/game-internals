# Nakayoshi to Issho (J)

Nakayoshi to Issho (Japan).nes

- MD5: dd31a319e94f85393be9f73031db8768
- SHA1: cc7877034eff7bcb97ac5f24e9f4f560de3a94a1
- SHA256: c98106700870a86dd2dd5d9ead035083ab9789e5da464e389f087d6de5fb6625

## Secrets

### Erase the saved games

Press **A + B + Select** together on the title screen. The game wipes all that it has stored, without a warning, and goes on. After that it asks for a new name.

Partly confirmed: the emulator ran the part that wipes the memory, and the page for a new name came. It was not compared with a cartridge that already had a saved game.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $FC69, RESET $FBC5, IRQ $FDCB.

Status: **read in the code; tried in MesenCE.**

`$45` new, `$44` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

Bank 3 $9AFB `lda $45; cmp #$07` fills $0400 to $06FE with $FF ($D11E) and copies $0300 bytes from there to the save RAM at $6500 ($C548).

### Leftover: endless lives

Bank 3 $9B28: Left held with A or Start on the title copies the byte at $FFDF to `$010F`. With another value than 0, `$010F` would keep the counter `$78` from going down (bank 0 $891A). In this cartridge the byte is 0, so nothing happens.

### Test notes

$9B01 ran when the three buttons were pressed.
