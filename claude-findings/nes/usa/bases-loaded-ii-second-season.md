# Bases Loaded II - Second Season (U)

Bases Loaded II - Second Season (USA).nes

- MD5: 7987d3624a51c4707b1dcb4a1eb2b2f3
- SHA1: f85894afb9e64ca3017f65c5502d488e78e82fca
- SHA256: 8fb48d4be73928a5bba48b5ef3a937417a7935f3bb7c0a74b124bd0c08fc1527

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Mapper 1, 16x16K PRG, 16x8K CHR. NMI $85F0, RESET $8001, IRQ $8694.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $816A. Buttons in `$56`, `$5D`, `$5B`, `$01`, `$5C`, `$5E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 7 $8869: `lda 5E; eor (5D),y; eor 5F53,x; ldx A7`
