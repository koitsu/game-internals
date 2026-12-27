# The Bugs Bunny Birthday Blowout (U)

Bugs Bunny Birthday Blowout, The (USA).nes

- MD5: b3bbfb4a149632ab9f89c5eaa92cf23a
- SHA1: e253dba7fc20ca8b12d0d013dc068c61acd8119b
- SHA256: b93582fb807af0eab95fefde7e188feb42b98571feb75533d29327203bfe2097

## Secrets

No secret that you can use was found. The words SOUND MODE are left over in the game, but it never shows them, and no sound test was found.

The rest of the game was only checked by a script, and nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $ED9F, RESET $E8C0, IRQ $EC21.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $EC5B. Buttons in `$F5`, `$1C`, `$0446`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

The open points were read by hand later; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SOUND MODE. They can be part of an ordinary menu; no button code that leads to them was found.

### The words SOUND MODE

"PUSH BUTTON" and "SOUND MODE NO" are entries 9 and $0A of the text list at bank 4 $B2DD (the second one is at $B3C2). None of the callers of the text routines $B154 and $B855 asks for entry $0A.
