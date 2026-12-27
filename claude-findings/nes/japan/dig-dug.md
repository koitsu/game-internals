# Dig Dug (J)

Dig Dug (Japan).nes

- MD5: 440d3308756edd2a6c8d43a74dd87d41
- SHA1: f211728a6f68bf4b91ed719fdf5bcc4658fea543
- SHA256: 5b6292839aa173757910867a9eef0e06d879b6979b3c51567fe270346bde7005

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C0FD, RESET $C000, IRQ $C2CA.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C28C. Buttons in `$03`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
