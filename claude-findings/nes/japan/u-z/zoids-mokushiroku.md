# Zoids Mokushiroku (J)

Zoids Mokushiroku (Japan).nes

- MD5: 66f1c0f29eb59d2a8d445769cc673579
- SHA1: cf992e9ae408e1cf4048d3df086fcb09963265e9
- SHA256: 3076fe1f35c859918c7b1917ffdaedaac738540bcff303ac6e511e2397e30868

## Secrets

### Two sentences as passwords

On the title screen choose PASSWORD, the third line. Two passwords are ordinary sentences:

| Password | Meaning |
|---|---|
| **きんぐごじゅらすかいたいな** | "I'd like to buy King Gojulas" |
| **ぱすわどにはぎるべいだ** | "For the password, Gilbeider" |

The marks ゛ and ゜ are characters of their own, so both passwords have exactly 16 characters: き ん く ゛ こ ゛ し ゛ ゅ ら す か い た い な, and は ゜ す わ と ゛ に は き ゛ る へ ゛ い た ゛.

Both do exactly the same: they take you straight to the last map, number **16**. In a new game the list shows only the maps 1 to 15, and you begin with the first. An ordinary password takes you to map 16 only when all 15 others are done.

1. Type one of the sentences. After the last character the screen with the leaders comes, if it is right.
2. Press **A** for each choice, then **EXIT**. MAP SELECT shows 16, and **A** starts it.

Confirmed: both were accepted in the emulator. All but the last character were written into the memory there, not typed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E9CF, RESET $FE00, IRQ $F491.

Status: **read in the code; tried in MesenCE.**

Buttons: `$02` held, `$06` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 2 $9010-$9029 compares the 16 characters at `$0688` with two lists at $E6CF and $E6DF (pointers in $E6CB and $E6CD).
- If one is the same, $902A sets `$C0`, `$7B`, `$BF` and `$C2` to 0, `$C3` to 1, `$40` (the map, 0 to 0F) to 0F and `$04DB` to the byte at $87E0, then jumps to $86AC. Other passwords go on at $904D.
- Characters: table at bank 2 $92D3. 01 is あ, 2C is わ, 2D is ん, 36 to 39 are the small ones, 64 is ゛ and 6E is ゜.
- The test of A and B on both controllers at $D2D1 is part of the two-player game.

### Seen in MesenCE

Both passwords open the screen with the leaders.

Seen in MesenCE (31 December 2026): with the first sentence `$40` = 0F, `$04DB` = 3, and MAP SELECT showed 16 with the name ミライヲ ワガテニ; Left, Right and Up did not leave it. A started the map. A new game gave `$40` = 0, map 1 and a list of 15. An ordinary password has 15 digits (`$90`-`$9E`), one for each map; $908E-$90A4 goes to $902A too when none of them is 0.
