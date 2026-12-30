# Knight Rider (U)

Knight Rider (USA).nes

- MD5: 5c6cf7e5eb795ada57a6d11cd14c72eb
- SHA1: cd2357bfc5ca4ad278a553e22d2d4c92c433038b
- SHA256: 90ac24010e3014cbee60f7856cf77d6289f09447d6af8ff6ad602b494b903296

## Secrets

### Skip the stage (in the pause)

1. While you drive, press **Start** to pause.
2. Hold **A + B + Up + Left** and press **Select**.
3. Let go of everything and press **Start** to go on.

The road is over at once and the big truck, the boss of the stage, comes. You still have to beat it.

Confirmed: tried in the emulator.

### Choose the mission with a password

1. On the START / PASSWORD screen press **Select** and choose PASSWORD.
2. Enter **MIYAZAWASAKAI**.
3. "Select mode" comes with the number 01. **Up** makes it higher. This is the mission to start with.
4. Press **Start**.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 4x16K PRG, 16x8K CHR. NMI $D362, RESET $C6EC, IRQ $FEFE.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 3 $FAA8. Buttons in `$049C`, `$049B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret password MIYAZAWASAKAI, and a stage skip

**Password MIYAZAWASAKAI.** Bank 1 $8847 compares the 13 letters in `$0669` with the table $883A `0C 08 18 00 19 00 16 00 12 00 0A 00 08`. With A = 0, B = 1 ... the table reads MIYAZAWASAKAI. It sets bit 7 of `$0676`, and $8058 then goes to a screen of its own at $AE36 instead of the game. Start leaves it. What the screen shows was not worked out.

**Stage skip.** While you drive, hold **A, B, Up and Left** and press **Select** as well (held buttons `$049B` = $EA, new press Select): bank 2 $97D2 sets `$0485` to 0, which ends the stage.

Seen in MesenCE (26 December 2026): press Select on the START / PASSWORD screen to reach the password. **MIYAZAWASAKAI** is accepted (`$0676` = $80), Devon says "Select mode" and shows a number that starts at 01. The code at $AE95 raises the number with **Up** (`$0677`). Start goes on with the game. What the modes are was not found out.

Seen in MesenCE (26 December 2026): the number is the **mission to start with**. With 04 chosen, Start leads to Los Angeles, San Francisco and Seattle already marked on the map and "Well done, Michael and Kitt. Are you ready for a vacation?" So the password is a **mission select**: Up raises the number, Start begins.

### Other places with more than one button

- bank 2 $97D2: `lda 049B; cmp #EA; bne 97E5; lda 049C; and #20; beq 97E5; lda #00; sta 0485` (A + B + Select + Up + Left)

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; see above.

### Read again: the stage skip works only in the pause

The check at bank 2 $97D2 is inside the loop that runs while the game is paused (Japanese version: loop at $97A8, entered from $95CF when Start is newly pressed while driving; the pause sets the lowest bit of `$04A0`). Pressing the buttons while the car drives does nothing. Held buttons `$049B` must be exactly $EA, Select must be new in `$049C`.

`$0485` = 0 is "no road left". Bank 3 $CAC9 (Japanese version) then ends the stage in the same way as at the end of the road: `$0649` = $12, and the stage number `$0498` goes up by 1. (`$2B` = 0 is the other way out: no shield left.)

To test: drive, Start, hold A + B + Up + Left, new Select, let go, Start: `$0485` = 0, then `$0498` one higher.

Seen in MesenCE (26 December 2026): first stage, buttons in the pause: `$0485` went from $FF to 0, and the truck came a few seconds after the pause. In the same drive without the buttons only normal cars came. The car did not fight in the test, so SHIELD GONE came; the next stage was not reached.
