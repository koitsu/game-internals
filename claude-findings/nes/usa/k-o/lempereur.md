# L'Empereur (USA)

Empereur, L' (USA).nes

- MD5: 13bc9e09e4e4d9a2d62217fe56735410
- SHA1: 87692a79a9a57074f8b7734f79e62dbda7cc8b09
- SHA256: 4a08faf6db996c4235add5b7db3024c7757514377b0c52ed5a55a557c670e458

## Secrets

No secret code was found. One button is not explained on the screen:

### Settings in the list of orders

Press **Select** in the list of orders: the menu Function opens, with the music, the speed and saving.

Not confirmed: this comes from reading the game's program. It was not tried in the emulator.

## Technical details

The script language of this game is explained in [koei/README-script.md](../../koei/README-script.md). `claude-findings/nes/koei/koei.py` decodes all its 917 routines.

Mapper 5, 16x16K PRG, 16x8K CHR. NMI $F64C, RESET $F500.

Status: **all button checks were read in the code, in the script language too; no secret found.** Nothing was run.

Pad routine: $F9F8. `$9C`/`$9D` held.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Like the other Koei games, most of the program is bytecode, run by a small interpreter. System call 16 ($FCF4) gives the bytecode the
pad. All reads go through one function, $C65F, apart from six in bank 8 that only look for Start.

### Result: no secret codes found

I read every caller of $C65F. Each one compares the pad with single buttons, never with a combination or a sequence.

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| Bank 8, six places | Start | skip the opening and other scenes |
| $CB8D | Select | leave the number entry with a special answer that the menus use |
| $C8D0, $CA38 and other menus | D-pad, A, B | choose, accept, cancel |

If controller 1 is not pressed, the game takes controller 2 on the screens that belong to no player.

### Reset

The RAM is cleared. No button check and no Reset counter.

### The scripts

All scripts that read the buttons were read, with all callers of the small helpers. They get the buttons with system function 16. `claude-findings/nes/koei/koeipad.py` lists the places, `claude-findings/nes/koei/koei.py` shows the scripts.
Select in the list of orders ($028A4 and $029CC, PRG offsets) chooses order 12 or 13, one more than the list shows; that is the menu Function ($0C000 bank, entries 2 and 6 of the table at $BA20). Select in the list of officers ($012EE) shows their other marks. Start skips the opening. No script compares two texts.
