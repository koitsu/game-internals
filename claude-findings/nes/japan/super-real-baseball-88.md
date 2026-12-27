# Super Real Baseball '88 (J)

Super Real Baseball '88 (Japan).nes

- MD5: ec8b7bbed9baa4d48e5e1e663267c871
- SHA1: 8f33bd1d582c0fd07c4b76b36c272186a8d118fe
- SHA256: 8ea837034ee5a3ce8e0f49f27356603b87757ed7d44ccc1eca5ec3835ab1364b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C01E, RESET $FF80, IRQ $FFFF.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C54E. Buttons in `$2D`, `$30`, `$2F`, `$2E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
