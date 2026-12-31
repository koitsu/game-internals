# Soreike! Anpanman - Minna de Hiking Game! (J)

Soreike! Anpanman - Minna de Hiking Game! (Japan).nes

- MD5: 0e6ef0120c2a908a164134358dfda4e0
- SHA1: f3643b64674bfeff327cf529d37f0f10e591d106
- SHA256: ade4b0de03d241043c96921de22f5fda36a002f3cafd7de07bfa1016ba3b3109

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F4DC, RESET $FE00, IRQ $FED3.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F615. Buttons in `$38`, `$30`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
