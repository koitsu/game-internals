# California Games (U)

California Games (USA).nes

- MD5: 0a50ec9900a3bb62d4ce21666c03dfc8
- SHA1: 1434426fdd6e87e0bfab2187a6b4bbda581a0f49
- SHA256: 9bed25316c5ea788f381c93c854830c57c41dad18d370700ee2456e80f362e45

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $FF88, RESET $FFB0, IRQ $FFB0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $85DD, bank 7 $FF99. Buttons in `$0B`, `$0C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
