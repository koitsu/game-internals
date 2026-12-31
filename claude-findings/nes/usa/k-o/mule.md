# M.U.L.E. (U)

M.U.L.E. (USA).nes

- MD5: f57f6f7164eb718227fa2526c3637939
- SHA1: 049708fd915e8647c77378cdf3a920904e15eba5
- SHA256: d4239781ca7061479d4920f7a4334ef911c553f0e8cf4a14d7169505a36d6d17

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $CE50, RESET $CEB6, IRQ $CE9D.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D043. Buttons in `$00`, `$09`, `$0A`, `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The pad routine is at bank 7 $D043 and reads four controllers into `$00`.
