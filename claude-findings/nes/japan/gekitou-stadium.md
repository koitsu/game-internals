# Gekitou Stadium!! (J)

Gekitou Stadium!! (Japan).nes

- MD5: 61594fb47b78ab5a23559ae9ab48858a
- SHA1: 1d34705a74d20936c17cfce1dcbc869f6a390b5c
- SHA256: 581840bda7be5fce4484f9a112b9e250ac1f8d8412490926ee14821b5c30cc27

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C003, RESET $FFD0, IRQ $FFD8.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C23A. Buttons in `$00`, `$01`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
