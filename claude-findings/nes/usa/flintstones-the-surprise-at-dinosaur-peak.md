# The Flintstones - The Surprise at Dinosaur Peak! (U)

Flintstones, The - The Surprise at Dinosaur Peak! (USA).nes

- MD5: 3fcadbbb283eae5fb9e67224a2dd3009
- SHA1: 12014e1a9522104c5e6af6aa7105d326c2e4e47b
- SHA256: 418ba8e0c8069302ab29acf2b9fd2f7f187fb3931b941b93593b2ac36d817570

## Secrets

### Debug mode (no damage, choose the stage)

1. On the title screen press **Select** once. This clears what you pressed before.
2. Press **A, B, Right, A, Down, Down, Down, Down, B, Left, Left, B, A**, then **Start**. DEBUG MODE opens.
3. Choose NORMAL or NOHIT (nothing can hurt you) and press **A** or **Start**.
4. A screen with a number opens. Change the number with the **d-pad**. **Start** begins the game at that stage. **A** plays the sound with that number, **B** stops it.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $F9D0, RESET $F7C1, IRQ $01FD.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $D330. Buttons in `$0102`, `$10`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- bank 7 $F31D: `lda 10; cmp F388,y; bcc F335; cmp F389,y; beq F32B; bcs F335; lda F38A,y; sta 0C`
- bank 7 $F355: `lda 10; cmp F3F8,y; bcc F36D; cmp F3F9,y; beq F363; bcs F36D; lda F3FA,y; sta 0C`

### Words in the program

These words were found as text: DEBUG, TEST MODE. They can be part of an ordinary menu; no button code that leads to them was found.

### Secret: title code

The title writes presses to `$06D0` (bank 4 $8BA1); Select clears the list. Start compares it ($8B6E) with $8B93 `80 40 01 80 04 04 04 04 40 02 02 40 80 FF`. Then DEBUG MODE opens (`$0445` = 0). `$0305` = 1 is NOHIT. Number screen: `$03CE`; the stage goes to `$05FB` (at most $4E).

The text TEST MODE is still there, but only one code is left, so it cannot be reached.

To test: watch `$06D0`, `$0305` and `$05FB`.

Seen in MesenCE (26 December 2026): DEBUG MODE opened with the choices NORMAL and NOHIT. A game was not started from there.
