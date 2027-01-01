# The Mutant Virus - Crisis in a Computer World (U)

Mutant Virus, The - Crisis in a Computer World (USA).nes

- MD5: 452e58e8e0d12baaa74c3189fb127c26
- SHA1: 39bb7bb470e10c43d767f488d84a069bb9168d87
- SHA256: 5e6c5849e85385009fec9fe6a6c4ec05aa7511b340848120c5ea107f5a3a8b40

## Secrets

### Stronger medicine with controller 2

1. Plug in a second controller and play until the **second area** or later.
2. Press **B on controller 2**.

For about 27 seconds your medicine counts double in the fight against the virus, so it spreads much better. Nothing on the screen tells you. After that the button rests for about the same time. You can use it **three times** in each level.

Confirmed: tried in the emulator in the third area, with medicine that was put into the virus by hand. After about 13 seconds there were 239 fields of medicine and 52 of virus; with A on controller 2 instead, there were 108 and 183. If you only shoot a little medicine, the difference is small. By the code it does nothing in the first area.

### Start in the third area

1. On the title screen hold **A + B + Select + Up** and press **Start** at the same time.
2. The game begins in the third of the five areas.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C16B, RESET $C000, IRQ $C16A.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 7 $C3C2. Buttons in `$39`, `$2E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Controller 2

- Bank 7 $D9CD: if the area `$3C` is 2 or more, B of controller 2 (`$2F`, $40) is tested while `$82` = 0. If `$83` is not 0, it goes down by 1 and `$82` becomes $FD.
- As long as `$82` is $80 or more, the routine at $FD00 works out the virus instead of the one at $FA00. The two are the same, but $FD00 uses the table $BD00 instead of $BE00 (bank 1). Only the values for the kind $F0 (your medicine) differ: they are doubled. Kind $E0 is the virus.
- `$82` goes down once per round of 13 frames: 126 rounds with the strong table, then 127 rounds without the button. `$83` = 3 at $E6A4 and $E923.

Seen in MesenCE (31 December 2026), area 3 after the start code: B on controller 2: `$83` = 2, `$82` = $FD and falling, $FD93 runs instead of $FA93. 60 virus fields were changed into medicine by hand in both runs, after B or A on controller 2. Medicine / virus after 200, 500 and 800 frames: 151/76, 212/54, 239/52 with B; 72/155, 87/179, 108/183 with A.

### Start code

Bank 7 $ED89: `$2E` with the bits $E8 while Start is pressed: `$3E` = 2. The game raises it by 1 before it begins ($8C56) and copies it to `$3C` ($E657): area 3. `$3C` = 6 is the ending, so there are five areas. Seen in MesenCE: `$3C` = 3; without the code 1.

### Words in the program

The word DEBUG is part of the story at the start: the player is called MASTER DEBUGGER RONALD W. TRAINER (bank 3 $8BEA).
