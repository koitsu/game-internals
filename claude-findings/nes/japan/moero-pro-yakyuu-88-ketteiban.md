# Moero!! Pro Yakyuu '88 - Ketteiban (J)

Moero!! Pro Yakyuu '88 - Ketteiban (Japan).nes

- MD5: f39fe620b93d7244744c4e6031160968
- SHA1: 398db4b5462beac24fb68cffc65e81eff1e1eda3
- SHA256: 17bae5f960bb2e65a39d3a2a398b85c69623063653d98826b9f0963a3852a7f6

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 92, 16x16K PRG, 16x8K CHR. NMI $869A, RESET $8100, IRQ $873F.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8224. Buttons in `$56`, `$5D`, `$01`, `$5B`, `$02`, `$5C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 7 $882D: `lda 5E; eor (5D),y; eor 5F53,x; ldx A7`
