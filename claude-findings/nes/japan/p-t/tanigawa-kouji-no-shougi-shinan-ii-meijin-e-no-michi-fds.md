# Tanigawa Kouji no Shougi Shinan II - Meijin e no Michi (J) (disk)

Tanigawa Kouji no Shougi Shinan II - Meijin e no Michi (Japan).fds

- MD5: 40009723f37205f9dadafece6b5f6a5e
- SHA1: 3cfff39aaa5e4192ca40c747c8004abc80a7204a
- SHA256: 2204cac2f8b47c6b5a9875603a03f92fe56aa6c2e5f462bc14bd53404a115dab

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at file 0 $6E4A, file 2 $C2A6. Buttons in `$C4`, `$C5`, `$C6`, `$C7`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up. The cartridge version of this game reads the controllers in the same way.
