# Musashi no Ken - Tadaima Shugyou Chuu (J)

Musashi no Ken - Tadaima Shugyou Chuu (Japan).nes

- MD5: aad28c98db32a3f1b5e94e738f7f993a
- SHA1: 06c42bcd976e3b15d4fdc8873c71adcb7c94c635
- SHA256: 23475666c538c13f2748d081e56646cbb3cef3287f9a378e89aa6a71cf8580b5

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $80A2, RESET $8000, IRQ $80A2.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $80EE, bank 0 $86A0. Buttons in `$02`, `$10`, `$C0`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
