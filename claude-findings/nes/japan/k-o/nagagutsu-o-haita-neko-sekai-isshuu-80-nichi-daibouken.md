# Nagagutsu o Haita Neko - Sekai Isshuu 80 Nichi Daibouken (J)

Nagagutsu o Haita Neko - Sekai Isshuu 80 Nichi Daibouken (Japan).nes

- MD5: 528dada6c1c81a7cc798497008d5fd73
- SHA1: dacdd94051ae885e66565df245783f82c82191a7
- SHA256: 59cfbd0721744f807e7d3fed22ef61c84dedd4e492da86876362e32de9f60712

## Secrets

### Controller 2 upside down

For this you need the microphone of controller 2 of a real Famicom.

1. On the title screen, make noise in the **microphone** at least **10 times**: ten short noises, each with a pause after it.
2. Hold **A + B + Down + Left** on **controller 2** and press **Start** on controller 1.

Now controller 2 works the wrong way round: Up is Down, Left is Right and so on, as if player 2 holds the controller upside down. While player 2 plays, Start and Select of controller 1 do not count any more.

Confirmed: tried in the emulator. After ten noises and the buttons, Up on controller 2 counted as Down and Left as Right; without the noises Up stayed Up. A whole game with two players was not played, so what happens with Start and Select is from the code.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $9255, RESET $800C, IRQ $92EE.

Status: **read in the code; tried in MesenCE.**

Buttons: `$02` / `$03` held (controller 1 / 2), `$04` / `$05` new, `$07` new noise. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80. Pad routine: bank 0 $958A.

### Code

- Title screen, bank 0 $BBBE: a new noise (`$07` bit 2) adds 1 to `$B2`.
- $BC14, when the game starts: if `$03` and 63 = 63 (A + B + Down + Left on controller 2) and `$B2` is at least 10, `$0F` = `$B2`.
- $95B9: when `$0F` is not 0, the four directions of controller 2 are changed with the table at $957A (Up and Down change places, Left and Right too).
- $9558-$956F: in the turn of player 2 the buttons of controller 2 become the buttons of the game. With `$0F` = 0 Select and Start of controller 1 are added to them; with `$0F` set they are not.

The American version, [Puss 'n Boots](../../usa/p-t/puss-n-boots-peros-great-adventure.md), is another program. The same check is not in it.

### Seen in MesenCE

`$B2` = 0A and `$0F` = 0A after the code. Up on controller 2 gave `$03` = 20, Left gave 80. Without the noises: `$0F` = 00 and Up = 10.
