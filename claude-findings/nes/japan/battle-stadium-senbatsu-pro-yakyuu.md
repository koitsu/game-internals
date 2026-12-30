# Battle Stadium - Senbatsu Pro Yakyuu (J)

Battle Stadium - Senbatsu Pro Yakyuu (Japan).nes

- MD5: 2d954db80047acfecc48ade107fc7895
- SHA1: 2170162942ca48737f361793434665ab9d28903c
- SHA256: b128a0da96175885fd6a5dd115fa7b7fb9c41af8de91d63c07a0ca99ca744437

## Secrets

### Debug menu

1. On the MODE SELECT screen choose **おやすみ** ("good night", bottom right) with **A**.
2. The game says goodbye and asks you to hold Reset while you switch off. Do not switch off.
3. Press **Up, Up, Down, Down, Right, Left, Right, Left, A, B, Start**.
4. A screen with the title DEBUG MENU opens. Choose with the **D-pad** and open with **A**:

| Line | What it does |
|---|---|
| OPENING | not tried; probably the opening |
| ENDING | plays the ending with the staff list |
| キャラジェネ | shows the picture tiles of the game |
| MAPをみる | shows four stadiums |
| サウンドテスト | sound test; **Right** raises the number |
| BGMテスト | music test; **Right** raises the number |
| がめんひょうじ | shows the screens of the game by number; **Right** raises the number |

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $FD00, RESET $FFE0, IRQ $C08E.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $FE0B. not listed.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: hidden menu

On the staff screen (the one with the programmers' names) press **Up, Up, Down, Down, Right, Left, Right, Left, A, B, Start** (bank 4 $B554, table $B5A2).
A **menu with 7 choices** opens ($BAD3). It looks like a test menu; from code only I cannot say what each choice does.

Seen in MesenCE (26 December 2026): the code opens a screen with the title **DEBUG MENU**. **Correction:** the right place is not a staff screen. On MODE SELECT choose **おやすみ** ("good night", bottom right) with A. The game says goodbye and asks you to hold Reset while you switch off. Enter the code there.

The seven choices are OPENING, ENDING, a character viewer (キャラジェネ), a map viewer (MAPをみる), サウンドテスト (sound test), BGMテスト (music test) and one more about the screen display. Below them stands 90-10-09 15-34-46, most likely the date and time when this version was made.

Seen in MesenCE (26 December 2026), the choices of the DEBUG MENU (D-pad chooses, A opens):

- **ENDING** plays the ending with the staff list.
- **キャラジェネ** shows the picture tiles of the game, with a set number at the top.
- **MAPをみる** opens STADIUM SELECT with four stadiums.
- **サウンドテスト** and **BGMテスト** get a number; Right raises it. The sound itself was not checked.
- **がめんひょうじ** (screen display) shows the screens of the game by number; 00 and 01 both showed MODE SELECT, and Right raises the number.
- **OPENING** was not opened.
