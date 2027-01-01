# The Bugs Bunny Birthday Blowout (U)

Bugs Bunny Birthday Blowout, The (USA).nes

- MD5: b3bbfb4a149632ab9f89c5eaa92cf23a
- SHA1: e253dba7fc20ca8b12d0d013dc068c61acd8119b
- SHA256: b93582fb807af0eab95fefde7e188feb42b98571feb75533d29327203bfe2097

## Secrets

No secret that you can use was found. All places where the game looks at the buttons were read in the code. Nothing was tried in the emulator.

The words SOUND MODE are left over in the game, but it never shows them, and no sound test was found.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $ED9F, RESET $E8C0, IRQ $EC21.

Status: **from code: all places that look at the buttons were read; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $EC5B. `$F5` = new, `$F7` = held (controller 1); `$F6` and `$F8` (controller 2) are read but never used.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### What was read

All uses of `$F5` (20), `$F7` (17) and `$0446` (7) are movement, the pause and leaving a screen. Reset ($E8C0) clears the memory and looks at no buttons. The game has no password.

### Words in the program

These words were found as text: SOUND MODE. They can be part of an ordinary menu; no button code that leads to them was found.

### The words SOUND MODE

"PUSH BUTTON" and "SOUND MODE NO" are entries 9 and $0A of the text list at bank 4 $B2DD (the second one is at $B3C2). None of the callers of the text routines $B154 and $B855 asks for entry $0A.
