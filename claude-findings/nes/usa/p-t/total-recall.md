# Total Recall (U)

Total Recall (USA).nes

- MD5: f7636e694eaa0b8c5c99b6bce29a76e1
- SHA1: fabbb3de50a9dfe49d657a9d1746fc0f8034925c
- SHA256: 3c264fc64be9b677c6bdf14ad023c1caebf617b91785f3a8c50c51caad5d5ecb

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C093, RESET $C196, IRQ $C182.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 7 $C07C, called once in each picture for controller 1 only. Held buttons in `$0E`, those of the time before in `$0F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Correction: the variables given here before were wrong; `$20` only holds the buttons while they are read, and then other things.

- Bank 7 $C423 and $C48C: Start for the pause.
- Bank 7 $C44B and $C469: in the pause, Right and Left choose one of the things you carry (`$EF`, 0 to 7; `$01` says which you have).
- Bank 7 $E25C, $E26E and $E27D: the scripts of the figures can ask for A, B and Up.
- Bank 7 $C2EC: Up calls $C525, which is only a return. Something was taken out here; it does nothing now.

Controller 2 is not read. Reset clears the memory and looks at no buttons.
