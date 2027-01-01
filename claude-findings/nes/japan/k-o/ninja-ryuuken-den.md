# Ninja Ryuuken Den (J)

Ninja Ryuuken Den (Japan).nes

- MD5: 026592190eb40035a3dd03e6d47aa702
- SHA1: fcd14af737d32eb33081262b91c609bea861aa77
- SHA256: 34e2b5b37349bac6217eb36532b3a7709d6eb0995e8e4410b6944bc5a00b6494

## Secrets

### Sound test

1. On the title screen hold **A + B + Select + Down + Left**.
2. Press **Start** and keep the five buttons held.

The sound test comes instead of the game.

Confirmed: tried in the emulator.

### Leftover: a stage select

The program still has a sound and stage select (**A + B + Up + Start**), but the line that would start it was taken out. You cannot reach it.

Confirmed: with the missing line put back in the emulator, the select appears and takes a number. In the real game it cannot be reached.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F907, RESET $FFDA, IRQ $FA0C.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 5 $9CEA, bank 7 $E811. Buttons in `$28`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Sound test and stage select

**Sound test.** On the title screen hold **A + B + Select + Down + Left** (`$28` = $E6). Bank 4 $8059 does not go on to $80AE as usual but runs the code between the two, the hidden sound test.

**Stage select.** Hold **A + B + Start + Up** (`$28` = $D8) when the game starts. Bank 7 $C0F5 then draws a number with $F0E0 and lets you change it: first `$0600`, then the stage `$6D`.

### Read again

- **Sound test:** the title is scene 0 of bank 4 $8046. The held buttons are looked at only after Start has ended the title ($8128 new Start, $813E), so holding them without Start does nothing (an earlier try had no effect). Then `$5C` = 5, `$038F` = $9A, `$038A` = $0F and the program goes to $BF98 with X = $43.
- **Stage select:** nothing calls bank 7 $C0E9. After the call at $C0D3 there are three empty instructions (NOP) where the call must have been. It was removed.

To test: title, hold A + B + Select + Down + Left, press Start, keep holding: `$5C` = 5, `$038F` = $9A.

Seen in MesenCE (26 December 2026): A + B + Select + Down + Left held on the title, then Start: `$5C` = 5, `$038F` = $9A and the line SOUND 00 on the title.

Seen in MesenCE (26 December 2026): the call was put back in the emulator memory only (JSR $C0E9 over the three NOPs at bank 7 $C0D7). With A + B + Up + Start held when the first stage began, the screen showed SOUND 00; Start there gave SCENE 00. A held with Right raised the number, and Start wrote it to `$6D` (05 and 0D were tried). The next stage was not played.

### Leftover in bank 5

Bank 5 is an older copy of the fixed bank 7, with its own pad routine ($9CEA) and its own interrupt ($ADCE: Start + Select held jumps to Reset). It writes the bank numbers to $5001 to $5003, where the cartridge has nothing, so it looks like a version for the makers' own hardware. No way into it was found. From code only.
