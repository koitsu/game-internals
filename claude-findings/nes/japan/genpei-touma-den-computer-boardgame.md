# Genpei Touma Den - Computer Boardgame (J)

Genpei Touma Den - Computer Boardgame (Japan).nes

- MD5: 6db3bf7f7a2a4bf2e3a7282f30412118
- SHA1: 40e035046db052af6f2c176ea7a0a99c6e20123f
- SHA256: f361a593f0cab08d365ae48c3884d97217b93c0b9f068fe277b32e54f2d66d61

## Secrets

### Flashing screen effects

1. On the title screen, hold **Select** and press **Start**.
2. The game starts as usual, but now the background flashes in a colour at certain events. For example, it flashes yellow when you hit an enemy in a fight. Normally these flashes are switched off.

You can also change this during the game: hold **Select** while a new turn begins. The flashes change from off to on, or from on to off.

Confirmed: tried in the emulator (the flash in a fight, and switching the flashes on during the game; switching them off again was not tried).

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $C4B4, RESET $C020, IRQ $C020.

Status: **read in the code; tried in MesenCE.**

Pad routine: bank 7 $C24C. Buttons: `$08` held, `$0A` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 7 $C3F7: title screen. A new press of A or Start is needed. If exactly Select + Start are held (`$08` = $30), `$10` becomes $FF. Seen: `$10` = FF with Select + Start, 00 with Start alone.
- Bank 7 $F603: Select held at the start of a turn flips `$10`. This is scene `$C4` = $0D (table at $C562); $F4EA goes to the next player (`$03A2`) or the next round (`$03A1`) and then opens it. Seen in normal play: with Select held when `$03A1` went from 1 to 2, `$10` changed from 00 to FF.
- Bank 7 $DB40: a hit in a fight, colour $28, $10 frames. Seen: with the code `$11` counts down from $10 and single frames have a yellow background; without the code `$11` stays FF and nothing flashes.
- Bank 7 $D8CA / $D8D0: ask for a flash of $20 or $10 frames in the colour in A (`$12`). The length `$11` is stored only when `$10` is not 0, so without the code nothing happens. Called from 16 places in banks 6 and 7.
- Bank 7 $C29E: while `$11` runs, writes colour `$12` into the background palette in one frame out of four.
- Bank 6 $9C3C also looks at `$10` and changes the screen colours for a moment; no caller was found.

The list at $D778 (`cmp $5A`) holds kinds of squares on the board, not buttons.
