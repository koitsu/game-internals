# Boulder Dash (J)

Boulder Dash (Japan).nes

- MD5: 1594f3c8af12093ccf8f689be65257bf
- SHA1: 00f5c52900c3d85058e09a2772568f5811aac311
- SHA256: 4be0879c915791093d9db48c7ee0ad591f07f6172890ae135e98e7820d995ea7

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 1, 2x16K PRG, 4x8K CHR. NMI $A2C7, RESET $FF80, IRQ $A2F3.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $A142. Buttons in `$29`, `$9B`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 0 $B6B0: `lda 9B; and #F0; cmp (55),y; beq B6BE; iny; iny; cmp (55),y; bne B6C8`
