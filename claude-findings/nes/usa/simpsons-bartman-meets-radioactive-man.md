# The Simpsons - Bartman Meets Radioactive Man (U)

Simpsons, The - Bartman Meets Radioactive Man (USA).nes

- MD5: 501f1d8cf5cfce79c896a3bfa4af94aa
- SHA1: 14c7842a2f2a248c424dd5d94869d774b96b4b32
- SHA256: 292a3f90cb91c7472e9bc35a4ebe732ed8a2517d8bb44e4f205441d5ccf84815

## Secrets

### The name CHRISTINE

A pink name flies across the screen. It does nothing else.

1. Hold **Select** while you switch the console on. Keep it held until the ACCLAIM logo and the page with the copyright texts are gone and the story begins.
2. Start a game. You must be on the **first screen of chapter one**.
3. You need the **first of the two special shots** with exactly **6** left; the number is at the top left.
4. Hold **A + Left**, so that Bartman runs left at full speed. **CHRISTINE** appears.

Confirmed: tried in the emulator. Without Select at the beginning nothing happens. For the test the 6 shots were set by hand, so it is not known how best to get them on this screen.

### Names behind the credits

Hold **Select** as in step 1. Then do not start a game, but let the story run to its end. The credits page (CONCEPT AND DESIGN ...) has small signs in the background. Normally they all say BARTMAN; now they show first names, such as GREGOR, CHIP, KYM, TED, KAITLYN and PHYLLIS.

Confirmed: tried in the emulator, but the test jumped to the credits page by hand.

### Skip a chapter under water

This works in the underwater part with the brown sea floor and the jellyfish.

1. Press **Start** to pause.
2. Press **Start** again and **keep it held**.
3. Press **Select**. You see the title page of the next chapter.

Confirmed: tried in the emulator, but the test jumped to this part by hand. The code for it is only in this part of the game.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $C11B, RESET $FFDB, IRQ $C19D.

Status: **read in the code; tried in MesenCE.**

Pad routine: the controllers are read at bank 15 $C58D. Buttons: `$049A` / `$049B` controllers 1 and 2 held, `$0723` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Select at power-on

- Bank 0 $8AC9: during the first two pages, every frame without Select held stores $FF in `$0771`. Only this place writes it. Seen: 0 with Select held to the end, $FF without or when it is let go too early.
- Bank 0 $9D60: the background of the credits page (state 1) comes from $9F34, or from $A0F4 if `$0771` = 0. Seen with both values.
- Bank 1 $A13F: runs on the screen `$052B` = 0, `$052D` = 4, where chapter one starts (list $9FB6). It needs `$0771` = 0, `$078A` = 1 (first kind of shot), `$0788` = 6 (shots) and `$0774` at least $F0 (full speed to the left). Then it makes an object.

Seen: with A + Left `$0774` = $F1 and the name appears. With Left alone `$0774` is only $C1 and nothing appears; without Select at power-on nothing appears either.

### Start + Select

Bank 4 $9082: a new press of Select with exactly Start + Select held goes to the state in `$0619` (2 = title page of the next chapter, which uses the counter `$076F`). It is only in this bank (state `$30` = 9). Seen: state 9 -> 2 -> 7. If Start is pressed only once the game is paused and nothing happens.
