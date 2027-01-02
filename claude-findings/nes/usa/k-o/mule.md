# M.U.L.E. (U)

M.U.L.E. (USA).nes

- MD5: f57f6f7164eb718227fa2526c3637939
- SHA1: 049708fd915e8647c77378cdf3a920904e15eba5
- SHA256: d4239781ca7061479d4920f7a4334ef911c553f0e8cf4a14d7169505a36d6d17

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $CE50, RESET $CEB6, IRQ $CE9D.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 7 $D02F, for up to four controllers. `$09` to `$0C` = held, `$06` = directions held and the other buttons new.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

In the auctions bank 7 $E067 copies the buttons of each player to `$58` to `$5B`. All tests are for single buttons: the menus (bank 2 $B05C and $BCF2), walking (bank 4 $8071), Select for the pause in a turn (bank 4 $8BFA) and the auctions (bank 5 $AE5F and bank 6). The game has no passwords. Reset looks at no buttons.
