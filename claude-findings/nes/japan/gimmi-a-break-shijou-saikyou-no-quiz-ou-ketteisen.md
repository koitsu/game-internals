# Gimmi a Break - Shijou Saikyou no Quiz Ou Ketteisen (J)

Gimmi a Break - Shijou Saikyou no Quiz Ou Ketteisen (Japan).nes

- MD5: 4f685da34c09355feb54530760b6ea30
- SHA1: 6aad95484dc275d5480bed59e32c8fe8438a43be
- SHA256: ecbd65549e1295ba9213f5f81b4936c0af7c712d591d506023fcc4981a715138

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $FF97, RESET $FF80, IRQ $FF9B.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $DC17, bank 7 $DCA2. Buttons in `$09`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
