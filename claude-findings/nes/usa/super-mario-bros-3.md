# Super Mario Bros. 3 (U) (PRG1)

Super Mario Bros. 3 (USA) (Rev 1).nes

- MD5: e883e0d43448d9fdd8ce626f75fe4e5d
- SHA1: a25d2dcbf6ec3634a84318bfe2cfe28d5331d815
- SHA256: 1ddc4b429490e298c05fa70389034107c0cb50f671c7c1baaa3f228224afc2e9

Super Mario Bros. 3 (USA).nes

- MD5: 85f0ddddfe4ab67c42aba48498f42fdc
- SHA1: 5f9019040fe23cb412a484e1ef430e59e589f9b4
- SHA256: c183811f6ce3a63ec59fc949a89b02141b779814276506de561fe1f8e85c94e4

## Secrets

No secret button code that works was found, in either version. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

A complete debug menu of the developers (choose the world, extra lives, change your power-up during play) is still in the game, but no way to open it was found.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $F486, RESET $FF40, IRQ $F795

Status: **from code, not yet run.**

Pad routine: bank 15 $FEBE. Controllers: new $F5/$F6, held $F7/$F8. The current player's buttons are copied to $17 (held) and $18 (new). Left and Right (or Up and Down) together are filtered out.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Result: no secret codes that work

### Leftover: a complete debug mode

A test menu is still in the ROM, but no route to it was found. (Addresses are in the ROM's bank 12; the code runs $2000 higher.)

- **The menu**, $8CC9: Up and Down pick the world, Select changes the number of players, A adds 5 lives, Start begins with debug mode on ($0160 = $80).
- **Ending shortcuts**: in that menu, controller 2 holding A + B + Right jumps to $9B7C, and A + B + Down to $985A. Both start long scenes, most likely the ending.
- **In play** with debug mode on: Select steps through the power-ups, Select with A or B held switches $0577, and the test at bank 4 $8427 skips a check before the player is hurt.

The title screen runs a list of steps from $A9BF, numbered 0 to 7 in $DE. The debug menu is step 7. Every place that sets $DE was checked: they give 2, 4 or 6, or add 1 in steps 0 to 4. Nothing gives 7. A test for controller 2 A + B at $8C35 is also still there, but the instructions behind it were replaced by "do nothing".

A second tool is at bank 0 $8918: Select would switch $7CFF on and off. A jump was put in front of it, so it never runs.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| bank 12 $8C55, $8C86 | Select, Start | title, 1 or 2 players |
| $CE62 | Start | pause |
| bank 13 $84A7 | D-pad, A | item box on the map |
| bank 5 $8E7A | A of either controller | enters a map space |

### Version: PRG0

Same result, the leftover debug mode included: all 166 uses of the button variables are the same.
