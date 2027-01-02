# Flight of the Intruder (U)

Flight of the Intruder (USA).nes

- MD5: 61ddd2b9df4ce17b97fd92d463b0ee79
- SHA1: a1ab935cc64465783c0812b8df146543d84bcc80
- SHA256: 754ec9a8c29d7c2fb8fc5f4fa9309349a9e7b8f5e77f70603f4a7460968911b8

## Secrets

None that you can use. Nothing was tried in the emulator.

### Leave the mission (switched off)

In a mission, **B + Start** together would end the mission at once. The makers left this in the program but switched it off, and nothing in the game can switch it on. Start alone is the normal pause.

From the code only.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C600, RESET $C000, IRQ $C68B.

Status: **read in the code; only a switched-off code found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 7 $CAE3, which reads each controller three times. Buttons in `$0520` (controller 1) and `$0521` (controller 2). `$0595` would exchange the two, but it is never set.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### B + Start

Three places test B and Start together: bank 0 $8BBE, bank 0 $A034 and bank 4 $A58C. They go on to the code that leaves the mission (`$0527` = 3) only if bit 7 of `$BA` is set. The only write to `$BA` in the program is the 0 at Reset (bank 7 $C3BC).

The other uses are the menus (bank 3 $A838 to $AC2B), flying and the pause. Reset clears the memory. There are no passwords.
