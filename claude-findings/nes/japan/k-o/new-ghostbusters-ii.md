# New Ghostbusters II (J)

New Ghostbusters II (Japan).nes

- MD5: 3144ac8ec3f7b9fe674d434c93900971
- SHA1: 81f13c913f065e1710f42154b264d4fcf3812fd4
- SHA256: e5f3bf014d22297940da3df304e55aa0b9a0efdfd3080b8276de4ec240b62771

## Secrets

### Hidden settings screen

On the black screen "HAL LABORATORY, INC." right after switching on, hold **A + B** and press **Start**. A settings screen opens:

- **KEY**: swap what A and B do (beam and trap).
- **RANK**: the difficulty.
- **BGM**: the music test. Left and Right choose a number, A plays it, B stops it.
- **SE**: the same for the sound effects.

Up and Down choose the line, Left and Right change it, and Start leaves the screen; the settings are kept for the game. Pressing Start without A + B only skips the HAL screen.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $FA7E, RESET $C000, IRQ $FB84.

Status: **read in the code and tried in MesenCE.**

Buttons: `$05` new, `$04` held; the expansion port counts too. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Settings screen

- Bank 0 `$8520`: Start new (`$05` AND `$10`); `$8526` tests held `$04` AND `$C0` = `$C0`. With A + B the next screen is the one at `$8146`, otherwise `$8140`. `$8146` is used nowhere else.
- The screen's routines are at `$8F80`-`$91EC`: line `$06ED`, values `$06EE` (KEY, 0-1), `$06EF` (RANK, 0-3), `$06F0` (BGM, 0-12), `$06F1` (SE, 0-35); the highest values are at `$9057`.
- Start (`$8F80`) copies KEY into the masks `$07E0` and `$07E1`, which the game uses for the beam and the trap, and RANK into `$07DF`.
- MesenCE: the screen opened; the music number could be changed; Start went on to the title.
