# Kyuukyoku Harikiri Stadium - '88 Senshu Shin Data Version (J)

Kyuukyoku Harikiri Stadium - '88 Senshu Shin Data Version (Japan).nes

- MD5: cb9ef54701e7881f2b4528c7ab390daa
- SHA1: 2736f85931281ef90f38fade188a5d404f1ee5a4
- SHA256: 5d85562d2b0d26b0ce158cb41d5f7bb2697527d956d62aac0a18c186c608005f

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 80, 8x16K PRG, 16x8K CHR. NMI $E4F3, RESET $F71C, IRQ $E5C5.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$3A`/`$3B` held, `$3D` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The routine at bank 7 $F7A8 checks at Reset whether all four directions are held on controller 2 and sets `$70` = 3, a test for the makers: in the first version, in MesenCE, the screen stayed blue. A normal controller cannot do that. The same check is in Heisei Gannen Ban, where it starts a memory test. The code for extra points of that version is not in this one.
