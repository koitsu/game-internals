# Doki! Doki! Yuuenchi - Crazy Land Daisakusen (J)

Doki! Doki! Yuuenchi - Crazy Land Daisakusen (Japan).nes

- MD5: f849e6c16861dda6094ee2dfa9ceb3e7
- SHA1: 4920c28991f6b3f343de4a501fbd1b6bf6ba0e0b
- SHA256: 1234d9e7ff74fa9d0efb4fd732fc28bbf344bfa1b48595b7616bbda322c807f8

## Secrets

### Passwords, with sound test, ending and the programmer's name

1. On the title screen choose **PASSWORD** (press **Right**) and press **Start**.
2. **Right** and **Left** walk along the letters, **A** takes the letter. The heart ♡ is also a letter; it is shown as an empty place.
3. After four letters press **Start**.

Three special passwords:

| Password | What you get |
|---|---|
| **! M G B** | **sound test**, with BGM (music) and EFT (sound effects) |
| **Z ! N *** | the text **PROGRAM BY N. KAWAMOTO**; A goes on to the game |
| **D W ♡ *** | the **ending** at once |

The normal passwords, in the order of the game:

| Password | Where you start |
|---|---|
| ♡ ♡ ♡ ♡ | the beginning |
| B L N K | gate 2 |
| M M C ! | gate 3 |
| P H X Y | gate 4 |
| G T R S | gate 5 |
| B C H K | gate 6 |
| H S V X | gate 7 |
| V Z L J | gate 8 |
| F M W S | gate 9 |
| Q P G L | gate 10 |
| M Z S X | inside SPACE WORLD |
| D B ♡ ! | a later place inside SPACE WORLD |

Confirmed: tried in the emulator, all 15. "Gate" is only our count of the gates between the attractions, not a name from the game.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F8AA, RESET $F800, IRQ $FE13.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 7 $FA73. Buttons in `$1F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Passwords; the last two are special

Bank 5 $9ABD compares the four figures you chose (`$074C`) with fifteen passwords at $9E62. The first thirteen lead to a stage. The last two (numbers 13 and 14) go to routines of their own, bank 7 $D44E and $D46C. The ROM also has the words SOUND TEST with BGM and EFT (bank 7 $E886), so one of the two is probably the sound test. The figures were not read as pictures here.

**Correction, read again on 26 December 2026.** The program ROM is switched in 8K pieces and the password routine works at $BABD, not at $9ABD. The table at $9E62 is therefore in 8K bank $04 (file offset $9E62 of the program), not next to the code. It holds 15 passwords of four letters:

`00 00 00 00`, `02 0C 0E 0B`, `0D 0D 03 1F`, `10 08 18 19`, `07 14 12 13`, `02 03 08 0B`, `08 13 16 18`, `16 1A 0C 0A`, `06 0D 17 13`, `11 10 07 0C`, `0D 1A 13 18`, `04 02 00 1F`, `04 17 00 33`, `1F 0D 07 02`, `1A 1F 0E 33`

The letters are A = 1 to Z = $1A without the vowels, ! = $1F, * = $33, heart = 0. The heart is drawn as an empty place. The addresses $D44E and $D46C given above for the last two were worked out with the same mistake and are not certain.

Seen in MesenCE (26 December 2026): all 15 were typed with the controller and accepted.

The other button tests are the menus, the pause, walking, jumping and throwing. Controller 2 has no function of its own.
