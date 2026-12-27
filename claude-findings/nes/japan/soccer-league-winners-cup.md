# Soccer League - Winner's Cup (J)

Soccer League - Winner's Cup (Japan).nes

- MD5: f541c00d8b04615f949777406a73fdae
- SHA1: b053f2849c7e8cb976b94937432ec16d898ee1dc
- SHA256: 6e31b8724dc2db8560e6b776f7661005e7851a54f72b6957f3398b9ee2a84962

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C1F4, RESET $FF80, IRQ $C239.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C0EB. Buttons in `$1E`, `$1F`, `$18`, `$19`, `$40`, `$46`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
