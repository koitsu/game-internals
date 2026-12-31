# Stanley - The Search for Dr. Livingston (U)

Stanley - The Search for Dr. Livingston (USA).nes

- MD5: 7d81f07b657b5c13444bebf8eea24e0b
- SHA1: c3ce8a957185f1add7a38e602aef4e3815ed17e1
- SHA256: 380b3ee203ec43a22c20c74b160de8b7915d7f913404b5209b9fc6e39bf5a544

## Secrets

### See the ending at once

1. Start a game and wait until you are in a level.
2. Press **Select**. A box opens with the word NEW LEVEL and eight letters.
3. Set the eight letters to **BCKPQRLC**. **Up / Down** changes a letter, **Left / Right** goes to the next one.
4. Press **A**.

The balloon rises, and you meet Dr. Livingston.

Confirmed: tried in the emulator. The letters were written into the memory by hand; the last step was done with the buttons.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C81A, RESET $FFA6, IRQ $C819.

Status: **read in the code; tried in MesenCE.**

Buttons: `$13` held, `$15` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Select during play (bank 7 $C9AD) opens the password box (bank 1 $B2A7). The letters are `$04D1`-`$04D8`, values 0-15 = B C D F G H J K L M N P Q R S T.
- A password that is not valid goes to bank 1 $B4CB. There it is compared with 00 01 07 0B 0C 0D 08 01 at $B4E7. If it is the same, the game jumps to $C929, the place where the balloon flight at the end also arrives ($D9F3).

### Seen in MesenCE

With the eight values in place, A showed the balloon and then the screen DOCTOR LIVINGSTON I PRESUME?
