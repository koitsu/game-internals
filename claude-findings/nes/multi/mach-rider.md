# Mach Rider (Japan, USA)

Mach Rider (Japan, USA) (En) (Rev 1).nes

- MD5: aefefec8c936c101f54ab65a898d53d4
- SHA1: 169494288b0424902ec29503229a828a8071e414
- SHA256: 7b7730399634179095479830a3dc1b46ef4af3865db650577d2006c2cc0cc789

Mach Rider (Japan, USA) (En).nes

- MD5: 3634d67bd54c9ef3eb156e4ad2aefdad
- SHA1: 8b9adc43a8143cfe91d757d5d23d75ffb83d97ff
- SHA256: 3fff29a6d9d63f4a9ecd23820d2e250818e1070f67a9ad692433a32ed93151c3

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8070, RESET $8000, IRQ $8147.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $80A3, bank 0 $ABCB. Buttons in `$0186`, `$0187`, `$09`, `$0A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The odd input is the cassette recorder, which saves the tracks that you design. The comparison with a word is a check of the RAM and the high score.
