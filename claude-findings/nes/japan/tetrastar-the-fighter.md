# Tetrastar - The Fighter (J)

Tetrastar - The Fighter (Japan).nes

- MD5: 0b9a5ce5546f4a3a7f6e772a4e57003b
- SHA1: f12b826f0fb4a8bec86ca26d067908f9d542c6fc
- SHA256: 5eefd3880e6dc4bb02f582761178ac4d2d28cd734b97bf8ef7f76f9be1c2b91b

## Secrets

### Test menu

1. On the title hold **A + B** and press **Start**. SOUND MODE opens.
2. **Up** and **Down** move, **Left** and **Right** change the value, **A** runs the line, **B** stops, **Start** leaves.
3. At first there is only SOUND. Press **Down** on the last line to open the next one, if the values fit.

Confirmed: tried in the emulator.

### Start with 9 ships

1. In the test menu press **Down** (SAMPLING opens while SOUND is 00).
2. Set SAMPLING to **02**, go **Up** and set SOUND to **65**, then press **Down** twice.
3. REST appears with 02. Make it **09** with **Right**.
4. Press **Start** and begin the game.

Confirmed: tried in the emulator.

### Invincibility

1. In the test menu set SOUND to **68**, SAMPLING to **0B** and REST to **09**, then press **Down** on REST. PHOENIX appears and says OFF.
2. Press **Right**, then **A**. It says ON. (**Left**, then **A** switches it off.)

A hit should then only make a sound.

Confirmed: tried in the emulator. That hits do no harm comes from reading the game's code.

### Stage select

1. Open PHOENIX as above. Make its number **FD**: hold **Right** until it is there (it does not go below 00).
2. Hold **Select** and press **Down**. A new line opens.
3. Choose the place with **Left** and **Right**. **A** starts there.
4. **Down** opens one more line that plays the scenes of the story.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $FA4D, RESET $FA21, IRQ $FA72.

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: the controllers are read at bank 14 $8402. `$17` new, `$16` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: test menu

**On the title hold A+B and press Start** ($C1AF). A menu with numbers opens (bank 2 $B61B).

Up and Down move, Left and Right change the value, A runs the line, B stops, Start leaves. At first you can use only the top line.
**Press Down on the last open line** to open the next one, if the lines above have the right values (all numbers hexadecimal):

| Line | What it does | Opens when |
|---|---|---|
| 0 | Sounds 0-7F | Always |
| 1 | Second sound list, 0-2F | Line 0 = 0 |
| 2 | **Your spare ships**, 0-9 (`$1F`, normally 2). Start takes the number into the game | Line 0 = 65 and line 1 = 2 |
| 3 | A number 0-FF; A switches **invincibility** on and off (`$56` bit 2) | Lines 0, 1, 2 = 68, 0B, 09 |
| 4 | Stage select, 43 places. A starts | Line 3 = FD, and hold Select |
| 5 | Plays scenes 0-0F | Below line 4 |

Line 2: the number goes to `$19`, which goes down by one with each ship you lose; below 0 the game is over (bank 15 $C161). Line 3: with bit 2 set, a hit only makes
a sound and does not destroy you (bank 14 $B67F).

Seen in MesenCE: the menu shows SOUND MODE with SOUND 00, next to a small picture. Right changes the number. I did not open the other lines.

Seen in MesenCE (26 December 2026): the menu opens; its heading is SOUND MODE and the first lines are SOUND and SAMPLING. The lower lines were not opened.

Seen in MesenCE (26 December 2026): the locked lines open. The way to 9 ships: in the menu press Down (line SAMPLING opens while SOUND is 00), Right twice (02), Up, Right until SOUND is **65**, then Down twice. The line **REST** appears with 02; Right raises it to 09. Start takes it into the game, which then began with LIFE 9.

With SOUND 68, SAMPLING 0B and REST 09 the next line opens. It is called **PHOENIX** and says OFF. That is the invincibility, but A did not switch it on in one try, so how to use the line is still open.

Seen in MesenCE (26 December 2026): PHOENIX is switched on like this: on that line press **Right, then A**. It says ON (`$56` = 4). Left, then A switches it off again. That a hit then does no harm is from code only.

### Read again: the stage select line

Bank 2 $B77F handles Down. On line 3 it needs `$0503` = $FD and Select held in `$16` ($B7D7-$B7E0); then the cursor `$33` = 4. Left at 0 does not wrap ($B7E5 stops at 0), so only Right leads to FD. The highest values of the lines are at $B8E1: 7F, 2F, 09, FF, 2A, 0F.

To test: PHOENIX line, `$0503` = $FD, Select held, new Down: `$050F` = 5 and `$33` = 4 (`$050F` goes up twice, so line 5 is open as well). A: `$2D` = 6 and `$2E` = $0A.

Seen in MesenCE (26 December 2026): SOUND 68, SAMPLING 0B, REST 09, PHOENIX open; its number was set to $FD by hand. Select held + Down: `$050F` = 5, `$33` = 4, and the lines STAGE 1-1 and VISUAL 00 came. A on STAGE started the stage there.
