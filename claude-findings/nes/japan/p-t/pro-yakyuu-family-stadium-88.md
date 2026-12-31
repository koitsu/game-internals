# Pro Yakyuu - Family Stadium '88 (J)

Pro Yakyuu - Family Stadium '88 (Japan).nes

- MD5: bbe8d8e62696f6c8b5d197217956d4b8
- SHA1: 8c22d4baa77f2adb666c9e7b5ac2b5ce3d8d3020
- SHA256: 613fd1e594cbe4173e3813d9cab4adaa2b720aa93b78c02d4277ea658d232aca

## Secrets

### Hidden team photo

1. Wait for the title screen with the menu 1P PLAY, 2P PLAY, WATCH, TEAMEDIT.
2. Hold **A + B** and press **Start**.

A grey photo of a baseball team appears, with a list of ten names below it, among them ひろさま, さいとう and まこ. They may be the makers of the game. [Famista '89](../f-j/famista-89-kaimaku-ban.md) has a page like this too.

Press **Start** to go back to the title.

Confirmed: tried in the emulator.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $F069, RESET $F000, IRQ $F000.

Status: **read in the code; tried in MesenCE.**

Pad routine: the controllers are read at bank 7 $F9AF. Buttons: `$09` / `$0A` held, `$0B` / `$0C` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Photo

Bank 7 $F5FD: when the title menu is left, A + B held (`$09` and #$C0 = $C0) gives state `$21` = $0A instead of $0C (team selection) or $17. State $0A ($F6A1) draws the picture with $B000, state $0B ($F6AF) waits for Start and goes back to state 3. Seen with the cursor on the first line, and again after pressing Down.

### Leftover: test buttons on a third controller

Bank 4 $BD21-$BE3A: a frame stop (`$0110`) and a test display (`$0111`), switched with Start and Select on a controller in the expansion port (`$01C6`, bit 1 of $4016). Both routines begin with an `rts` ($BD20, $BD45), and no call to the routine that reads this controller ($F9AC) was found, so it cannot work.

### Other checks

The tests for B with a direction in banks 6 and 7 (`$0127`) are ordinary controls of the players on the field.
