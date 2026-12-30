# Zanac (U)

Zanac (USA).nes

- MD5: e110005398a060e940e28815c2e42941
- SHA1: e960ef2315135abf430fcc80ad9fd24a20e38f16
- SHA256: 6c2712647738612b6b0e75599469ff6b6218b87f0915ec64d6993770492a35f3

## Secrets

### Choose the area: press Reset 13 times

1. Switch the console on. Then press **Reset exactly 13 times**.
2. Press **Start** to open the menu.
3. Choose the area (1 to 12): **Left** goes up, **Right** goes down. The number is shown at the top of the menu.
4. Choose CONTINUE. GAME START always begins at area 1.

For areas 11 and 12 there is one more step, or you start at area 10: hold **Up**, press **Select** to move to CONTINUE, then press **Start** with Up still held.

With one Reset too many it does not work. Switch off and begin again.

Confirmed: tried in the emulator.

### Sound test

1. Hold **A + B** while you switch the console on or press **Reset**.
2. Let go when the title appears. SOUND TEST is shown.
3. **Left** and **Right** choose a sound from 1 to 35, **A** or **B** plays it.
4. Press **Reset** to leave. There is no other way out.

Confirmed: tried in the emulator.

### Another ship

It only looks different.

1. Wait until the title is there. (If you hold the buttons too early, the sound test starts.)
2. On the menu hold **A + B** and press **Start**.

Confirmed: tried in the emulator.

### Hidden music

1. Hold **Select** on controller 1 at the game over. Another song plays.
2. In area 10, hold **Select** when the music starts again after a fortress. Another song plays there too.

Confirmed in the emulator: the game chooses the other songs. Nobody listened to them, and for area 10 no fortress was really beaten.

### Extra line in the ending

1. Finish the game and wait until the credits are over (about 51 seconds into the ending).
2. Hold **A + B** on **both controllers**. The line "SEE YOU AGAIN IN GUARDIC." appears.

Confirmed: tried in the emulator. (The ending was started there by hand.)

### Debug mode: only with a Famicom keyboard

A normal NES cannot do this. It needs the keyboard of the Family BASIC set.

1. Switch on and press **Reset exactly 9 times**.
2. On the title screen type **@ C O M P I L E** and the **RETURN** key.
3. Press **Start** to pause, then use these keys:
   - **CLR HOME**: 255 lives
   - **INS** and **DEL**: next or previous area
   - **ESC**: fastest shooting; it also wins a fight against a fortress at once
   - **RETURN**: fast scrolling
4. **Select** in the pause changes the number of a weapon. **Select** in play gives you that weapon; the same one again raises its level.

Confirmed in the emulator with an imitated keyboard: the code, CLR HOME and ESC. The rest, and the names of the keys, come from reading the game's code.

## Technical details

Mapper 2 (UxROM), 8 x 16K PRG, CHR-RAM. Addresses are in the fixed bank (bank 7) unless noted.
Status: **from code; the area select (1), the sound test (2), the alternate ship (3), the hidden music (4) the ending message (5) and the debug mode (6) were run in MesenCE.** Only joypad/Reset secrets; gameplay secrets not examined.

Buttons: `$F7/$F8` held, `$F5/$F6` newly pressed (P1/P2).
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The Reset counter

`$DF68`, called only from the RESET handler (`$E7EC`), looks for `35 53` at `$0102`:
- missing (power-on): write it and zero `$0199`, `$019A`, `$019B`; set area `$7D` = 1
- present (Reset button): `INC $019A`

So `$019A` = Resets since power-on. Two places read it, both testing for an exact value, so one
Reset too many misses it (the count wraps after 256).

### 1. Area select: Reset 13 times

`$E1C9`: when `$019A` = 13, Left/Right on the GAME START / CONTINUE menu change the area number
`$7D`, from 1 to 12 with wraparound, on either controller. **Left raises it, Right lowers it.**

1. Power on, press Reset 13 times.
2. Press Start to open the menu, pick an area with Left/Right.
3. Choose CONTINUE. GAME START always begins at area 1 (`$CC50`).

Areas 11 and 12 are lowered to 10 (`$CC48`) unless **Up is held** when Start is pressed (`$CC40`).
Up also moves the cursor to GAME START, so: hold Up, press Select to move to CONTINUE, then
press Start with Up still held. This check also applies to a normal continue.

Seen in MesenCE: after 13 Resets, Left four times changes the AREA number at the top of the menu from 1 to 5, and CONTINUE starts area 5.
Right once gives area 12; it starts area 10 without Up and area 12 with Up held. After 12 or 14 Resets, Left does nothing.

### 2. Sound test: hold A+B as the title screen appears

`$E013` -> `$E439`. Hold A and B (either controller) through power-on or Reset. After release,
"SOUND TEST" is shown: Left/Right pick 1-35, A or B plays. There is no exit except Reset.

Seen in MesenCE: SOUND TEST and a number are shown.

### 3. Alternate ship: hold A+B when starting a game

`$CB58`. Hold A+B while pressing Start on the menu. Graphics set 1 (bank 4) is loaded over sprite
tiles `$14-$1F`, which are the three frames of the player's ship. Only the graphics change here.
Press A+B after the title is up, or the sound test starts instead.

Seen in MesenCE: the ship has another shape.

### 4. Hidden music: hold Select (controller 1)

- **Game over** (`$D0D1`): song 35 plays instead of song 4.
- **Area 10** (`$E9EE`): song 33 plays instead of 25 when the area music restarts after a fortress.

No other direct load of either song number was found, apart from the sound test.

Seen in MesenCE: with Select held at game over the code takes the branch for song 35, without it not. I did not listen to the song.
In area 10 the music routine picks song 33 with Select held and song 25 without. For this test the area select led to area 10 and the
routine was called by hand; no fortress was beaten.

### 5. Ending message: both controllers hold A+B

`$E5EA`. After the credits, and roughly 51 seconds (12 x 256 frames) into the ending, holding A+B
on **both** controllers prints an extra line under the credits: "SEE YOU AGAIN IN GUARDIC." (text at `$E749`). It does nothing else.

Seen in MesenCE: the line appears with A+B held on both controllers, and does not with A+B on controller 1 only.
The ending was started by hand (memory values that mean "last boss beaten"), not by finishing the game.

### 6. Debug mode: Reset 9 times + Family BASIC keyboard

`$E229`: when `$019A` = 9, the title screen scans a Famicom keyboard (`$E76C`) for the 9 keys in
the tables at `$E254`/`$E25D`: **@ C O M P I L E RETURN**. Wrong keys are ignored. Success sets
`$019B`, which survives Reset. The keyboard uses expansion-port lines, so a stock NES with
joypads cannot enter it. Key names rely on the known keyboard matrix; the table spelling out the
developer's name supports the mapping.

With `$019B` set:
- the alternate ship is always used
- a score digit shows frames per game loop (`$CCE3`), i.e. a slowdown meter
- while paused, Select cycles a weapon number 0-7 (`$D3C1`); in play, Select grants that weapon,
  and granting the same one again raises its level (bank 6 `$8812`)
- while paused, keyboard keys (`$D3FF`): CLR HOME = 255 lives, INS / DEL = next / previous area,
  ESC = fastest autofire, **and it wins a fortress fight at once**, RETURN = fast scrolling
- how ESC wins the fight (`$D43E`): `$C2` counts the parts of the fortress that are still alive. During a fortress fight ESC sets it to 0, and bank 6 `$B9EB`
  then treats the fortress as beaten

Seen in MesenCE, with a keyboard imitated by a script that answers the game's reads of `$4017`:

- After 9 Resets the 9 keys are accepted on the title (`$019B` = $FF).
- CLR HOME while paused: the lives display goes from 1 to 254.
- ESC while paused in the first fortress: after unpausing, the fortress is destroyed and the 4000 bonus appears. Without ESC the same fight goes on.

The script answers by key position in the matrix, so it does not prove the names printed on the keys. INS, DEL, RETURN and the weapon number were not tried.

### Not covered

All direct reads of the button variables were listed; indirect accesses were not searched for.
