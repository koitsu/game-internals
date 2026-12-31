# Sqoon (J)

Sqoon (Japan) (Rev 1).nes

- MD5: 087bfaee8de28c5f919eefc6bab194ff
- SHA1: 7f5e0c6f75de5381ee6f4ed97aeac92b0fceff9c
- SHA256: 8a40a97174e28ff55b1bf898a7c33b1fa19ad1215d4fa2cb230b0e694e6dbbc0

Sqoon (Japan).nes

- MD5: faa16a71eca9e5f627613f8b6d9c72a8
- SHA1: dd9399f604993303e5c4b396a3c4dc8a571a326a
- SHA256: 415c0b96c5b97796c4f52c3a550f24b2dc778a503907be35ed62194e9edcff18

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8055, RESET $8041, IRQ $8132.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8167. Buttons in `$21`, `$1F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.

### Leftover: Select does nothing

At `$8FCC` the game tests Select, but both results go to the same place. The American version has the same leftover at `$8F82` (`usa/p-t/sqoon.md`).

### Version: first release

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8055, RESET $8041, IRQ $8132.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Sqoon (Japan) (Rev 1).nes`.
