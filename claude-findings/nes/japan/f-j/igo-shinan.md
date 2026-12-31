# Igo Shinan (J)

Igo Shinan (Japan).nes

- MD5: b4a0c1d23b1fa7339bf84b99278a477f
- SHA1: 7d013527fe4d527c67ec31492f26008079d996d9
- SHA256: 78ffd1ac2f632bb555302480bcc95d8b76a0fa8d5c3818eef162a2b8a779c17f

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $C200, RESET $C400, IRQ $FFF0.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 1 $C5C6. Buttons in `$2F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up. The four games of this series (`igo-shinan`, `-92`, `-93`, `-94`) were compared; they read the controllers in the same way.
