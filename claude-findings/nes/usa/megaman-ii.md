# Megaman II (U)

Mega Man 2 (USA).nes

- MD5: 302761a666ac89c21f185052d02127d3
- SHA1: 54d53b46b961ba8b80ef57309bb0d78995d740a2
- SHA256: 9f5fa21062933e89c4f923d7755b6df185b054e84d9b5a6ef54216ac4dd67070

## Secrets

### Birds instead of stars

This changes only the picture.

1. On the stage select screen choose a boss.
2. **Hold A** while the screen that shows him opens, until he has landed.
3. The stars in the background turn into little flapping birds.

Confirmed by the user.

No special password was found.

## Technical details

Mapper 1, 16x16K PRG, CHR RAM. NMI $CFF0, RESET $FFE0, IRQ $FFE0.

Status: found by reading code. The birds were then seen on screen by the user.

Pad routine: $D0D7. `$23` / `$24` controllers 1 and 2 held, `$27` / `$28` new.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: hold A while a boss is introduced

Choose a boss on the stage select screen and **hold A** while the screen that shows him opens. The **stars in the background turn into little
birds (chicks)** that flap: they switch between tiles $80 and $81, turned the other way round, instead of the plain star tiles from $30.

It must be held at the moment the boss has landed. The game looks at A once, at bank 13 $81F1, and stores the answer in `$0420`. The star routine at
$8358 reads it. It changes the picture only.

### Passwords

A 5x5 grid with 9 dots. The check starts at $A415: it first uses the five dots of row A for the number of energy tanks, then needs every
boss to be either "beaten" or "not beaten", never both or neither. No pattern is treated specially.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| bank 13 $A1EF, $A21B, $A335, $BBF0 | Start, Select, D-pad | title, difficulty, password or stage select |
| bank 13 $80AB to $80B1 | D-pad, Start | stage select |
| bank 13 $920B to $9242 | D-pad, Start | weapon menu |
| bank 13 $9F6F to $A173 | Start | skip the story |
| bank 14 $8178 to $8CE0, $DA6C to $DF51 | all | play |

Controller 2 is read but never used.

### Reset

No button is read there.
