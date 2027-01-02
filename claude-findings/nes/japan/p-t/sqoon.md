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

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8055, RESET $8041, IRQ $8132.

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 0 $8167. Held buttons in `$1F`, new ones in `$21`. One controller is read at a time.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- $8445 and $84D1: Select and Start on the title. $80EC: Start or Select in the demo.
- $8ABF and $90C9: Start for the pause.
- $8F91 to $8FBE: the directions and the two shots.
- $9E44 and $9EA6: B, for the shot.
- Bank 1 $F6DA: held B changes one value of a sound effect, as in the American version.

### Leftover: Select does nothing

At `$8FCC` the game tests Select, but both results go to the same place. The American version has the same leftover at `$8F82` (`usa/p-t/sqoon.md`).

### Version: first release

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8055, RESET $8041, IRQ $8132.

It has the same 17 tests of the button variables as the first ROM; the addresses differ.

The addresses above the version sections are those of `Sqoon (Japan) (Rev 1).nes`.
