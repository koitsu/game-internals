# Spy vs Spy (J)

Spy vs Spy (Japan).nes

- MD5: 7786c3ee39adf0dce438480a158e650f
- SHA1: 465c5f4373a525f918b34adf8a2bc2737adb9c12
- SHA256: 36d280cbe89b4e4fd1cae5f9634f3366878a381a661a0d019d470637d4d5608c

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 185, 2x16K PRG, 1x8K CHR. NMI $8092, RESET $8000, IRQ $FEED.

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 0 $80E6. Held buttons in `$09` (controller 1) and `$0A` (controller 2); `$0B` is only for the expansion port while reading. `$0D` is a copy for each spy in turn ($DF7A, $DF89).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- Bank 1 $D93F: any button leaves the first screen.
- Bank 1 $E596: one button at a time from the table at $DB09, for menus and pause.
- Bank 1 $DF9B: the two spies.
- Bank 0 $9B18: any button leaves the last screen.

The American version was read too and has no secret either (`usa/p-t/spy-vs-spy.md`).
