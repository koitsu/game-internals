# Wily & Right no Rockboard - That's Paradise (J)

Wily & Right no Rockboard - That's Paradise (Japan).nes

- MD5: 44c5a3db3e0b2fc04cff34294598928f
- SHA1: fc62a8232b96e098f9175870f7cd0d38068e7770
- SHA256: d36bd983ad8b87103a7298c80ae0aba05acf01220f3a679c85499b22b67785cc

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 16x16K PRG, no CHR ROM. NMI $C009, RESET $FF70, IRQ $C159.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 1 $815B. Buttons in `$89`, `$8A`, `$23`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
