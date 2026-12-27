# The Punisher (U)

Punisher, The (USA).nes

- MD5: acfccd5290264f7c5cd9608d13440578
- SHA1: 0ebc706efb7b098c34e1e074328485655fd8b749
- SHA256: b8e8a41deeb9c06a76f95dc7a3078f89de534511c7cde2979eff23932cdbe3da

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E6E6, RESET $E54A, IRQ $E712.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E83D. Buttons in `$93`, `$94`, `$02E9`, `$02EA`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
