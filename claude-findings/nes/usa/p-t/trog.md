# Trog! (U)

Trog! (USA).nes

- MD5: d256518393b65baafbddacc1618e10a6
- SHA1: 72c4a17f5f9cd75d6b6407b001558530711184a3
- SHA256: cd861303a5cfe9c93026351725215847660165280287bf511baaaf78811d7061

## Secrets

None found. The button tests of the whole game were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $F008, RESET $C06F, IRQ $C06F.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 5 $85ED, bank 5 $865D. Buttons in `$2E`, `$2F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The comparison that the script found belongs to the fading of the colours, not to a name.

### Read in the code

Start and A or B are tested for both players ($C5BE, $E883, $E89E), and the choice of the level at $D550 is the ordinary one. The best scores stay after Reset: $C0E2 checks the list at `$0685` and its sum in `$06A8` before it is filled again. The names in the list ($D3AF) take letters only.
