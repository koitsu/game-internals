# Popeye (World)

Popeye (World) (Rev 1).nes

- MD5: 1a64fbc39fc787db51bd838f1a8f4a81
- SHA1: 1ef97e56922d6741d6f0833c503ceb4fd170240e
- SHA256: 627778c32328dbd8865a0f2cc1d5a4a0c1b4f897b28597a37a3ac83a39800849

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C701, RESET $C649, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $EEA4. Buttons in `$7A`, `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 0 $D0B4: `lda 00; ldx 64; cmp C3E9,x; bcc D111; cmp C3EA,x; bcs D111; lda 6F; and 7C`
