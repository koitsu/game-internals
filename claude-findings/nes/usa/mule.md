# M.U.L.E. (U)

M.U.L.E. (USA).nes

- MD5: f57f6f7164eb718227fa2526c3637939
- SHA1: 049708fd915e8647c77378cdf3a920904e15eba5
- SHA256: d4239781ca7061479d4920f7a4334ef911c553f0e8cf4a14d7169505a36d6d17

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $CE50, RESET $CEB6, IRQ $CE9D.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D043. Buttons in `$00`, `$09`, `$0A`, `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
