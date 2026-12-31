# Super Mogura Tataki!! - Pokkun Mogurar (J)

Super Mogura Tataki!! - Pokkun Mogurar (Japan).nes

- MD5: 26b7b89a02e27559b1a4643827c9d942
- SHA1: 6440aa751233aa91461c18f75af1b66fd562ca59
- SHA256: dd657680528145758c17dba9109ad91914dbc19c94cf61862f050b168ba804fe

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $FC80, RESET $FF81, IRQ $FC92.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 1 $E3D5, bank 1 $FECA. Buttons in `$00`, `$01`, `$74`, `$75`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up. The game is played with its own mat with buttons; `$76` and `$77` hold the mat.
