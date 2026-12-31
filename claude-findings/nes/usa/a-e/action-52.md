# Action 52 (Active Enterprises)

Action 52 (USA) (Unl).nes

- MD5: 40a187f5b786ebcb97fcea8fc07af079
- SHA1: d9d3ccb541b96af7bc932dbc74b373ef2ccc3135
- SHA256: da64ad65123867a9bb69ce74ebeb27f014294f9418785837a14e1aa2ed267e96

Action 52 (USA) (Rev A) (Unl).nes

- MD5: 3f7c897c7341d4d0aff8a84128cedb02
- SHA1: bf89b88329469c3721796a2533042f3c1eade91a
- SHA256: 5c9a2d6a21af2968ef816e0a2c84bd811c91939645520c7b38ed2d27e592f96f

Action 52 (USA) (Rev B) (Unl).nes

- MD5: 0417314372a71f515d77b6929182e819
- SHA1: 0b5da363f74c7d3753fcd4891e9041a892287842
- SHA256: 217ee7715eee22f616cb0ae167e43695f76259aba48ca0193a578c4d5fff65b8

## Secrets

No secret button code that can be used was found, in any of the three versions. The controls of the menu and the games were read, but not everything was tried in the emulator.

- The menu opens where you left it, because the cartridge remembers the page and the position.
- Two hidden restart checks are left over in the cartridge, but they can never be reached.

## Technical details

Mapper 228, 96x16K PRG, 64x8K CHR. NMI $8006, RESET $FFD8, IRQ $8006.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 94 $80BC. each game has its own copy of the routine: `$0340` (pad 1), `$0342` (pad 2), with `$0348`/`$0349` = 1 while nothing has changed. The menu uses `$F5`/`$F6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes that can be used

The cartridge holds a menu and many separate games built on the same program. None of them has a table of buttons or a counter of correct presses.

| Where | Buttons | What they do |
|---|---|---|
| menu ($83F6, bank 32) | Up, Down, Left, Right, Select, Start | move, change page, begin |
| a game's opening screen ($A9B1, bank 0) | Start / Select | begin / restart the game's opening |
| in play | Start | pause |
| game over screen ($AA9B, bank 0) | Select / Start | move the choice / accept it; one of the choices goes back to the menu ($FFE8) |

### Leftover: another program in the menu's bank

Bank 32 also holds a second program from $894B to about $9100, with its own start ($8169) and interrupt routine ($8952). Nothing jumps to the start.
It has two hidden checks of its own, neither of which can be reached:

- **A+B held on controller 2** ($8977) restarts the machine.
- A signal on bit 2 of $4016 (the microphone on a Famicom controller) that changes four times ($8CFB) also restarts it, if the counter `$0115` is 10.

It counts restarts in `$0115`. Its text at $8024 reads "Copyright 1991 ACTIVE ENTERPRISES All Rights Reserved by Author Driver Version 2.09".

### Reset

The menu page and position are stored in the cartridge's own small memory ($5FF0-$5FF3), so the menu opens where you left it. No reset trick.

### Version: Rev A

Same result. About 10,000 bytes differ from the first release, but all 1,085 uses of the button variables are the same.

### Version: Rev B

Same result. It differs from Rev A in only a few places, and all uses of the button variables are the same.

### Reset

No Reset secret. The menu program (bank 32) contains a copy of the hidden Reset counter of [Galaxian (J)](../../japan/f-j/galaxian.md) (45 or 10 Resets, `$0115`), at $8169 to $81A8, but it is left over and cannot be reached: nothing in any of the three versions jumps to $8169, and the instruction before it is an endless loop ($8166). Seen in MesenCE (Rev A): the menu ran after power-on and after two Resets, and the counter code never did.
