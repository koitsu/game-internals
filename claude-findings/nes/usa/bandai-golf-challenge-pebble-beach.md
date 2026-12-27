# Bandai Golf - Challenge Pebble Beach (U)

Bandai Golf - Challenge Pebble Beach (USA).nes

- MD5: 6ac16745086644917f63b1ae01a5b5aa
- SHA1: d6c49e8c02d61206d42d9ea2c172c34d8061cbf7
- SHA256: 98c4403c44ad5b3d2516a46af37c831510d2d2b5a467b065bce8cf4570505366

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8436, RESET $83D3, IRQ $8A77.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8B9A. Buttons in `$14`, `$02`, `$17`, `$12`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
