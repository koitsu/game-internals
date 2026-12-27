# Dragon Warrior (U) (PRG1)

Dragon Warrior (USA) (Rev 1).nes

- MD5: 161f31d9d8995838dee57a679dade537
- SHA1: 66809063b828197d1fe12232ebd08ec0a498aa04
- SHA256: fc87483cbf5554c00022aff777d2dad453ee159964cfe20c5a84c25a7c5f427a

Dragon Warrior (USA).nes

- MD5: 04ecd6bf8fc486c60c16c0a15c3ddb83
- SHA1: a794907cdfc17c6056320ac2810461976c5d3403
- SHA256: 2b531ddcb6c145ab9a1877cb6a5c1dfa251dc5bf6345ac079f719d67433c4ca0

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1 (MMC1), 4x16K PRG, 2x8K CHR, battery save. NMI $FE67, RESET $FFD8, IRQ $FD3A.

Status: **from code, not yet run.**

### Controller reading

$C608 reads controller 1 into $47. Controller 2 is never read.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret codes found

$C608 is called from 16 places. Each one checks a single button or a simple group. None keeps a
history of presses or asks for a combination.

### Other checks

| Where | What |
|---|---|
| $BCCF, $BDAE (bank 2) | Opening and title: Start (or Select) |
| $A900, $BA97 (bank 1), $C857 | Menus and name entry: directions, A, B |
| $C31C | A timed pause in the text. Holding Start keeps it waiting |
| $CA9F | Walking: Start pauses, A opens the command menu, directions move |
| $EDC2 | "Dead" screen: A or Start |

The name you enter also decides how your numbers grow. That is normal game design and
not a cheat, so it was not worked out here.

### Reset

RESET clears all RAM ($FDA0). It counts nothing.

### Version: PRG0

Same result. Only 3 bytes differ, none in button code.
