# Days of Thunder (U)

Days of Thunder (USA).nes

- MD5: 0c16219329fbe5f423ed76b570d99f45
- SHA1: c731c934c2e7511653c7db96f937370665d069e6
- SHA256: 206e1781c684dc46c3f0561a7ac2c40992560d600c36662497b262148ec509d5

## Secrets

### The gallery of the makers

Spell DAZE. The number of times you press **B** is the place of the letter in the alphabet, and **A** ends the letter.

1. Leave the game alone until the logo with PRESS START TO PLAY is shown (about 30 seconds). It stays for some seconds only, so be quick.
2. Press **B** 4 times, **A**. That is D.
3. Press **B** once, **A**. That is A.
4. Press **B** 26 times, **A**. That is Z.
5. Press **B** 5 times, **A**. That is E.

A GALLERY opens: pictures drawn by the makers of the game, with jokes about where they work and who they are, and a wish for a merry Christmas. Any button shows the next of the 9 pictures. After the last one the game starts again.

Confirmed: tried in the emulator. (All 40 presses were made in time by the emulator; three of the pictures were looked at.)

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $8059, RESET $FDF5, IRQ $805C.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: used directly by $FE6B. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 5 $9794 calls $FE6B: B raises `$0245`, A compares it with the letter `$0244` of the table $FEA2 ("DAZE"). A wrong letter starts from the beginning. Pictures: bank 5 $8B00-$8D50, number `$EE`. The logo waits longer the bigger `$0548` is.

Seen in MesenCE: the gallery, with the real presses.
