# Tarot Uranai (J) (disk)

Tarot Uranai (Japan).fds

- MD5: 9305c3eafeaa99a0009737cba754ae10
- SHA1: d39a1f32a6eddb5c95d4fd789d13f38c16e7585a
- SHA256: 27ed468870f3a3bd3ac3eef4b3079a7e35bb9deb597fab6e50433e3f2a3bbe95

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

The disk system BIOS reads the controllers: `$F5`, `$F6` new, `$F7`, `$F8` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.

When the cards are drawn, both controllers work (`$F7` and `$F8`, file 7 `$9D8C` and `$9ECB`).
