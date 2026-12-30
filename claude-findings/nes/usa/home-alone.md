# Home Alone (U)

Home Alone (USA) (Rev 1).nes

- MD5: 1fc8d23d088e7922f25732f175d7c7c6
- SHA1: c06b41334f4068888b24eefda0b5a2099277f0a6
- SHA256: 1c5f0c58d9469cad794b808423587158c4a2991f89935faf5ff1d5e2e6131224

Home Alone (USA).nes

- MD5: f646db4c77682840d320d2d5a3dceae7
- SHA1: eb77a23e36325a4d7b6ec9757cb167e356c15c9e
- SHA256: 5476222d6a212df231809c01de7d549537de1696d0f44ad1427eedec804557bc

## Secrets

### Hidden thank-you page

A message with nine names, probably families of the programmers, "AND OF COURSE CRICKET". It changes nothing in the game.

1. Wait for the screen with the copyright and the credits. It comes when you switch the console on, and again whenever the title screen is left alone for about 8 seconds. It stays for only about 4 seconds.
2. Let go of all buttons.
3. Hold **Up + Left + Select + A + B** together, and nothing else.
4. Change to **Down + Right + Start + A + B** together, and nothing else.
5. Press any button to leave the page.

You can use either controller. It works in both versions of the game.

Confirmed: tried in the emulator with one version. The other version has the same code.

## Technical details

Mapper 4 (MMC3), PRG 8x16K, CHR 16x8K. NMI `$E3D6`, RESET `$E000`, IRQ `$E4D1`.

Status: **from code; the title screen code was run in MesenCE.**

Pad routine `$E579`: held `$0E` (pad 1) / `$0F` (pad 2).
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bank 2 `$8000`-`$9FFF` is mapped at `$A000` when it runs, so its internal calls are $2000 higher than the addresses here.

### Secret: hidden thank-you page

While the copyright and credits screen is showing:

1. Hold **Up + Left + Select + A + B** all together.
2. Then change to **Down + Right + Start + A + B** all together.

A second page appears: "EXTRA SPECIAL THANKS TO THE FOLLOWING", then nine names (members of the programmers' families,
going by the surnames), ending "AND OF COURSE CRICKET". It stays until a button is pressed.

- Bank 2 `$804B`-`$80B2`. The first combination must be exactly `$57` (`$8075`), the second exactly `$AB` (`$808C`).
  No other button may be held. Between them they use all eight buttons.
- Either controller works.
- All buttons must be released first (`$8072`). The whole thing has to be done while the screen is up, about 4 seconds
  (`$0A` counting 255 frames).
- The page's text is at `$822E`.

**When the copyright screen appears:** at power-on (`$E102`), and again each time the title screen is left alone for about
8 seconds (`$E140`). Pressing Reset skips it and goes straight to the title, so wait at the title in that case.

The page is only a message. It changes nothing in the game.

Seen in MesenCE: the page appears with the nine names.

### Other checks

| Where | What |
|---|---|
| `$8025`-`$803E` | Title: any button continues |
| `$8748`-`$8793` | Menu with 3 choices (`$2A`): Select changes, Start confirms |
| `$E1CF` | Start opens the pause screen |
| `$E1E5` | Select changes the item to use |
| `$E258`, `$E263` | A and B in normal play |
| `$C4FE` | Directions in normal play |

### Reset

`$E0CA` looks for "RAND" at `$06FC`. If it is there (a warm Reset), the copyright screen is skipped. RAM contents are also
mixed into the random number seed at `$0700`. There is no Reset trick.

### Version: PRG0

Same result: all 18 uses of the button variable are the same. The changes are in three places in banks 4, 6 and 7.
