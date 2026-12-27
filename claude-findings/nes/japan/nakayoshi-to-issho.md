# Nakayoshi to Issho (J)

Nakayoshi to Issho (Japan).nes

- MD5: dd31a319e94f85393be9f73031db8768
- SHA1: cc7877034eff7bcb97ac5f24e9f4f560de3a94a1
- SHA256: c98106700870a86dd2dd5d9ead035083ab9789e5da464e389f087d6de5fb6625

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $FC69, RESET $FBC5, IRQ $FDCB.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FD61. Buttons in `$45`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
