# Kaettekita! Gunjin Shougi - Nanya Sore! (J)

Kaettekita! Gunjin Shougi - Nanya Sore! (Japan).nes

- MD5: 0f4fab6d681ed893dce253b1b74c7b27
- SHA1: d9a360e215856b97bfb58ba62e3f036867e71ed5
- SHA256: 091a437999349b952a5b39552c132aa4a4b7f4c6d3b41ea6b462192518dbb569

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $FF00, RESET $C000, IRQ $FFC0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FE0D. Buttons in `$2A`, `$2B`, `$F5`, `$F6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
