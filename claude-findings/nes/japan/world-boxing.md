# World Boxing (J)

World Boxing (Japan).nes

- MD5: bf28924c7ecbace0eac6886c809fd30e
- SHA1: 64ea1aa5bcb09cf4f917755d34603ecc4deea67e
- SHA256: 495fbb8255b8958e3ab47b1ed8353a01824015d3fa0a9c3bc03d91af1aeb7e68

## Secrets

### Debug menu with sound test

1. Hold **A + B** on both controllers while the title appears.
2. On the title menu hold **A + B** on controller 1 and press **Start**.
3. The DEBUG MODE menu opens. **A** chooses, **B** goes back:
   - **SOUND TEST**: **Left** and **Right** change the number, **A** plays.
   - **MODE CONFIG**: DAMAGE STOP, EXECUTE TIMER and PHOTO MODE. **A** switches each one.
   - **DEMO TEST**: shows scenes of the game, such as the opening, a KO, winning titles, and the ending.

Confirmed in the emulator: the menu and the sound test. The other two lines come from reading the game's code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $8003, RESET $C000, IRQ $C000.

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: the controllers are read at bank 6 $89A0. `$0347`/`$0348` new, `$0349`/`$034A` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: DEBUG MODE

1. **Hold A+B on both controllers while the title appears** (bank 0 $8203).
2. **On the title menu hold A+B on controller 1 and press Start** (bank 0 $8547).

The **DEBUG MODE** menu opens (bank 0 $9E33). A chooses, B goes back:

- **SOUND TEST**: EFFECT, SOUND, VOICE. Left and Right change the number, A plays.
- **MODE CONFIG**: DAMAGE STOP, EXECUTE TIMER, PHOTO MODE. A switches each one.
- **DEMO TEST**: shows the scenes OPENING, KO, 1 TITLE GET, 3 TITLE GET, CHARENGE CHAMP, PLAYER LOSE and ENDING for CHARACTER 0-2.

Seen in MesenCE: the menu shows SOUND TEST, MODE CONFIG and DEMO TEST. The sound test opens with EFFECT, SOUND and VOICE.
