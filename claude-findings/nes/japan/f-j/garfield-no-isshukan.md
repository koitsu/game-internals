# Garfield no Isshukan (J)

Garfield no Isshukan (Japan) (En).nes

- MD5: 58ae3379c06a85e47f1f8e347b086a19
- SHA1: 8ec3c42e0b788eb7f3e1b1d0e6b3495a6a92a05d
- SHA256: 682c6d255760c8379eb42345623e19da55e5bce39cdc06aded620cd12e3eeb5f

## Secrets

### Choose the stage

1. Wait on the title (PUSH START).
2. On **controller 2**, press **B + Up + Left** together. Press no other button.
3. Let go and press them again for each stage that you want to skip: once for the second stage, twice for the third, and so on up to 8 times for the ninth and last. The 9th time brings you back to the first.
4. Press **Start** on controller 1.

Nothing on the screen or in the sound tells you that it works, so count well.

Confirmed in the emulator: after 3 and after 8 times the game began in other places. Without the code, and with the same buttons on controller 1, it began in the first stage.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $C063, RESET $C000, IRQ $8080.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 4 $A16B. Controller 1: `$3B` held, `$3D` the picture before. Controller 2: `$3C` and `$3E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Choosing the stage

Bank 7 $F124, on the title (`$0302` = 3) as long as Start is not pressed: if `$3C` is $52 (B + Up + Left) and was not $52 in the picture before (`$3E`), the stage `$0311` goes up by 1, and 9 becomes 0. In the game $F1D1 adds 1 after each stage; at 9 comes the ending ($F31E).

Seen in MesenCE (1 January 2027): three times = `$0311` 3, eight times = 8, nine times = 0. The number stayed the same after Start, and the picture was another one than without the code. Controls: without the code, and with B + Up + Left on controller 1, it stayed 0. Pressed in the game itself: nothing.

This is the only use of controller 2. The others are walking, jumping and hitting, Select for the thing in use ($D23E) and Start for the pause. Reset looks at no buttons.
