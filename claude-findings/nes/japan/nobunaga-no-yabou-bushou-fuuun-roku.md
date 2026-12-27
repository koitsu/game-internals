# Nobunaga no Yabou - Bushou Fuuun Roku (J)

Nobunaga no Yabou - Bushou Fuuun Roku (Japan) (Rev 1).nes

- MD5: a8615666779168b6d5fb57d6287f5550
- SHA1: 7d8ca8290e6ce38e8d5a5a793fc1735d9b9fc615
- SHA256: fb4cfad2bab4d5344f7fec050c3a0bdaddb6305e3419d385f7e8846208817c56

Nobunaga no Yabou - Bushou Fuuun Roku (Japan).nes

- MD5: 4cc1ea5837f19d92a655eb5fe6003656
- SHA1: e17f295673f1b8ea3cf0f08483527d647ed72242
- SHA256: 3f95f5df462cbb47f974eed08440927e1b6ec3a63751de3a9159f632888ffb66

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 5, 32x16K PRG, 32x8K CHR. NMI $F60C, RESET $F500, IRQ $FE9C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 31 $F9C1. Buttons in `$95`, `$96`, `$97`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 5, 32x16K PRG, 32x8K CHR. NMI $F60C, RESET $F500, IRQ $FE9C.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Nobunaga no Yabou - Bushou Fuuun Roku (Japan) (Rev 1).nes`.
