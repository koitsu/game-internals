# Momotarou Dentetsu (J)

Momotarou Dentetsu (Japan).nes

- MD5: c1c707689f32316950b726c668a571eb
- SHA1: d05b3e5f047997e7be4a396f39d0e6bea70addb3
- SHA256: f06cacedb7552b25197ba49761b1359aa1e35726f620bd601216e4a9c8c20f13

## Secrets

### Take over a computer player, or give it back

1. It is the turn of a computer player. Hold **Select** before the dice is thrown. The game waits as long as you hold it.
2. Press **A** once and let go of Select.

This player is now yours. The dice still rolls by itself this time, and then the train waits for you to move it. By the program the player stays yours in the later turns; we did not play on to see it.

If you press A a second time while Select is held, the computer plays again. Its character may then be another one than before, because the game picks it at random.

Confirmed: tried in the emulator. By the program it should also work the other way round in your own turn, when the dice is there: your player then goes to the computer. That was not tried.

## Technical details

Mapper 2, 16x16K PRG, no CHR ROM. NMI $C140, RESET $C097, IRQ $C1B6.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 15 $C4A3. Both controllers are put together: held buttons in `$36`, new ones in `$39`, those held the time before in `$3C`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Human or computer

Bank 15 $EB38, the loop of the dice: if A is not held and Select is, $EB3E waits for a new A and calls $EBA7. That routine changes `$029B` of the player whose turn it is (`$0260`): not 0 (computer) becomes 0 (human), and 0 becomes $80 to $83 at random, a computer player with one of four characters.

Seen in MesenCE (1 January 2027): `$029B` went from $81 to 0 with one press of A, and to $83 with two. With Select held and no A it stayed $81, and the computer threw the dice after Select was let go. After the change the dice rolled without another press, and the train then stood still for 10 seconds, until the end of the test; without the change the computer moved it.

Left over: bank 15 $C4DE would start the game again when only Start is held and Select is pressed, but nothing calls it. In the emulator these buttons did nothing. The other uses of the buttons are ordinary: menus, the map and texts.
