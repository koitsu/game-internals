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

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

The script language of this game is explained in [koei/README-script.md](../../koei/README-script.md). `claude-findings/nes/koei/koei.py` decodes all its 1206 routines.

Mapper 5, 32x16K PRG, 32x8K CHR. NMI $F60C, RESET $F500, IRQ $FE9C.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$95` / `$96`; pad routine bank 31 `$F9C1`, system call 17 (through `$ED33`), used by `$C658`, `$C686`, `$C700` and `$CA7D`. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The game is Koei bytecode. It was taken apart with `claude-findings/nes/koei/koei.py`, and every call that reads the pad was read. Start skips the opening (bank 1 `$A003`). The rest are menus. No American version is in the collection.

### Version: first release

Its bytecode was taken apart too (1205 functions, 1206 in Rev 1). No other button checks were found.

The addresses above the version section are those of `Nobunaga no Yabou - Bushou Fuuun Roku (Japan) (Rev 1).nes`.
