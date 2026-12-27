# Hana no Star Kaidou (J)

Hana no Star Kaidou (Japan).nes

- MD5: 3f3933c224f21212c54d9f41f008a03f
- SHA1: 590bd485ba399338afca0ae1845f9401801ee91f
- SHA256: 7a20de61ae1343e3f7ba81c7167e50374e0060099e08e4257c74fc25972b2463

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

Parts of a test mode of the makers are still in the game, but they cannot be used.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $FFA1, RESET $FFAE, IRQ $FFA8.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$B2`/`$B3`. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.

### Leftover

Controller 2 could go to the next stage (bank 7 $D384) and change the weapon (bank 6 $925A), but a byte in the ROM ($C003 = 0) switches both off.
