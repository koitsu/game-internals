# The Last Ninja (U)

Last Ninja, The (USA).nes

- MD5: 0636e5501b0bfe3fd7007191c1e92649
- SHA1: 81aa9eff337293caef26008575fca2a44dd69a5b
- SHA256: d9d8b18ce859f9f3a578752d3d471d4f2ada6b4bf542961a54a767f63cdfca2b

## Secrets

### Cheat power on controller 2

The game rewards you for drowning again and again in one place.

1. Play the first level until you come to the water with the moving things to jump on (the fifth screen).
2. The way out of that screen must be open. Then fall into the water there 6 times, over the whole time the console is on. One game has 5 lives, so you need a second game.
3. At the 6th fall you lose all your lives and GAME OVER comes. After it the game says: ISN'T THAT LUCKY! YOU GOT CHEAT POWER ON JOY PAD TWO.
4. Now controller 2 can do this:
   - **Select**: end the level
   - **A**: next screen
   - **B**: screen before
   - **Start**: open or close the way out

It stays on until you switch the console off.

Confirmed: tried in the emulator. (The screen with the water was reached there with the cheat itself, the way out was opened by hand, and not all falls were done in one go. All four buttons of controller 2 were tried.)

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E000, RESET $E141, IRQ $8000.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $E73E. `$04` / `$05` = held buttons of controller 1 / 2, `$0356` / `$0357` = new.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Text CHEAT POWER

Bank 5 $A694 has the text **CHEAT POWER**, in the list with the other lines of the game. The scan took `$15` and `$16` for the buttons, but the program uses them mostly as an address, so the buttons of this game were **not really checked**. The way to the text is the open question for this game.

### Other places with more than one button

- bank 7 $C772: `lda 15; ldy #00; cmp (B6),y; lda 16; iny; sbc (B6),y; bcs C7A6; lda 15`
- bank 7 $C77F: `lda 15; ldy #04; cmp (B6),y; lda 16; iny; sbc (B6),y; bcc C7A6; lda 17`

### Words in the program

These words were found as text: CHEAT, SECRET. They can be part of an ordinary menu; see above.

### How cheat power is switched on

Correction: the way to the text is known now, and the open question above is answered.

- `$0307` is set to 6 at power-on (bank 7 $E1A0).
- First level (`$7C` = 0), screen 4 (`$47` = 4; handler list bank 6 $966D, entry 7 = $9720): each time the player drowns (`$0453` = 0 and not on the moving object) while `$07DF` is not 0, `$0307` goes down by one (bank 6 $97AE). At 0 the lives `$7D` become 0 and the score is cleared. What sets `$07DF` on this screen was not read.
- With `$0307` = 0, a new game shows the text (bank 7 $E4C9, text 5, bank 5 $A653).
- Controller 2, bank 7 $E504: Select sets bit 7 of `$7C` (end of level), A next screen, B screen before, Start toggles `$07DF`.

To test: watch `$0307` go from 6 to 0. For a quick test of the effects set `$0307` to 0.

Seen in MesenCE (26 December 2026): `$0307` was set to 0 by hand. In the first level A on controller 2 went to the next screen (`$47` from 0 to 1). The six falls into the water, the text and the other three buttons were not tried.

Seen in MesenCE (26 December 2026): on screen `$47` = 4 with `$0346` = 1 (this makes `$07DF` = 1 when the screen is entered, $FAFB) and `$0307` = 6, the five lives of one game took `$0307` from 6 to 1 by drowning. In another run with `$0307` = 2 the second fall made it 0: lives gone, GAME OVER, then the page CHEAT POWER, and in the next game A on controller 2 went to the next screen. How a player opens the way out of that screen (bit 0 of `$0346`) was not followed.

Seen in MesenCE (26 December 2026): with `$0307` = 0 by hand, in the first level: Start on controller 2 changed `$07DF` from 0 to 1 and back, A went to the next screen (`$47` = 1), B back (`$47` = 0), and Select ended the level (`$7C` = 1, a street with a yellow car).

Read again on 31 December 2026: the buttons are not in `$15` / `$16`, as the first scan thought; those are only used while reading. Controller 2 (`$05`, `$0357`) is looked at only at bank 7 $E509 to $E53E, the cheat power. The other places are play, the screens between the levels and the list of the best. Reset ($E141) looks at no buttons, and it sets `$0307` back to 6.
