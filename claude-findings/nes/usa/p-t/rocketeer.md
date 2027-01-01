# The Rocketeer (U)

Rocketeer, The (USA).nes

- MD5: 65a171441eb9fa208d5a5424fc536d24
- SHA1: 60275936257d0ac799b2e7fc8e35e73c0fc08285
- SHA256: d6e455164bc1574d0a0e3df97a0d963f9f1b280844cb459dee2a4e14712ef324

## Secrets

All codes are typed on the CHAPTER CODE screen: choose CONTINUE. **Up / Down** changes a digit, **Left / Right** moves, **Start** ends.

### Skip a stage, and fill up everything

Type **169963491**. The game says that the code is wrong, but it has worked. Now type a real chapter code or start the game. During play:

- hold **Select + Start**: the stage ends and the next one comes.
- hold **A + Select + Start**: full energy, full rocket fuel and 99 shots.

Confirmed: tried in the emulator. If you press A first, you jump or shoot; that does no harm.

### No dying

Type **169963491 twice**. When your energy is gone you do not die. The other buttons above work too.

Confirmed: tried in the emulator.

### Look at the story pictures as long as you like

Type **000000047**. The game says that it is wrong, too. The story pictures now wait until you press **A**.

Confirmed: tried in the emulator.

### Chapter codes

The ordinary codes of the chapters, in order: 111111111, 490629312, 435765818, 775454215, 318469417, 040473312.

After three wrong codes the game goes back to the beginning, and the two special codes count as wrong ones.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C000, RESET $FFA2, IRQ $FFA2.

Status: **read in the code; confirmed in MesenCE.**

Buttons, one byte each: `$03CE` Right, `$03CF` Left, `$03D0` Down, `$03D1` Up, `$03D2` Start, `$03D3` Select, `$03D4` B, `$03D5` A. Pad routine: bank 15 $FABC.

### Code

- The eight codes are at bank 13 $8FCF, nine digits each. The first six are the chapters. The seventh adds 1 to `$0623`, the eighth adds 1 to `$0624`. `$16` counts the tries.
- Bank 15 $D345: when `$0623` is not 0 and Select (`$03D3`) and Start (`$03D2`) are held: with A (`$03D5`) `$05C5` = 8 (energy), `$05B0` = A0 (fuel), `$05BF` = 99 (shots); without A `$0597` = 1, the stage ends.
- $D775: energy is 0; when `$0623` = 2 the timer of dying (`$0629`) is not started.
- Bank 13 $AE5D: when `$0624` is not 0 the timer of a picture (`$15`) stops at 1. $AF38: A goes on.

### Seen in MesenCE

Both codes were typed with the buttons: `$0623` = 01 and `$0624` = 01.

Seen in MesenCE (31 December 2026): with `$0623` = 1, A + Select + Start gave `$05C5` = 8, `$05B0` = $9F and `$05BF` = $63, and Select + Start began the next part; without the code neither worked. With `$0623` = 2 the last hit left `$05C5` at 0, $D77C did not run and the player walked on; with 1 the screen CONTINUE / END came. With `$0624` = 1 the first page of the story stayed for 1900 frames; without it the pages changed by themselves.
