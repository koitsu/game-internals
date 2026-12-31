# Wrath of the Black Manta (U)

Wrath of the Black Manta (USA) (Rev 1).nes

- MD5: d064ddf6ba30be2989b59cd33318e17d
- SHA1: 88ccb98a1fd0eed3034b2a4c748a4e60f8620f4d
- SHA256: 562aafd05f8610af75fd260837cbe82b88ae19f10e614bd3aa97b1bfd0d491b8

Wrath of the Black Manta (USA).nes

- MD5: fcb7fa2bb16fa07a600b0a78955e4ad8
- SHA1: 8eb25e1af72e4851f9be71cebd1568ab6f67e652
- SHA256: ba6dd9cb4f59560ca3b2f751f11cd8b09f4b0dc40a09b71e60959744f8fe6af7

## Secrets

### Passwords that do not work

The Japanese version, [Ninja Cop Saizou](../../japan/k-o/ninja-cop-saizou.md), has button codes for the title screen that start at a later stage. The list is still in the American game, but the game never looks at it. There is no password screen either.

| Left over in the game | Was meant to start at |
|---|---|
| **Down, Up, Down, Up, B, A, Down, B, Start** | stage 1 |
| **A, B, A, A, A, Up, Down, B, Start** | stage 2 |
| **Select, A, B, B, A, Select, Down, Up, Start** | stage 3 |
| **Right, Right, Down, Down, Up, Up, B, Select, Start** | stage 4 |
| **Down, Right, Left, B, A, B, Select, Select, Start** | stage 5 |
| **Up, Left, Left, Right, B, Select, A, Select, Start** | stage 6 |
| **A, B, A, Select, Select, Select, Right, Up, Start** | the boss of stage 1 |

Tried, but it did not work: the codes for stage 2 and stage 6 were entered on the title screen, and the game began at stage 1. The other codes do nothing either: the part of the program that would check them is never used.

The Japanese code for invincibility was not found here.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $817C, RESET $FFD8, IRQ $FFD5.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 6 $81F0. new `$3E`, held `$31`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Passwords

Bank 1 $B5C8 compares nine presses with seven fixed passwords ($B609). They are the same as in the Japanese version, [Ninja Cop Saizou](../../japan/k-o/ninja-cop-saizou.md):

| Buttons | `$054A` (stage) | `$4A` |
|---|---|---|
| Down, Up, Down, Up, B, A, Down, B, Start | 0 | 0 |
| A, B, A, A, A, Up, Down, B, Start | 1 | 0 |
| Select, A, B, B, A, Select, Down, Up, Start | 2 | 0 |
| Right, Right, Down, Down, Up, Up, B, Select, Start | 3 | 0 |
| Down, Right, Left, B, A, B, Select, Select, Start | 4 | 0 |
| Up, Left, Left, Right, B, Select, A, Select, Start | 5 | 0 |
| A, B, A, Select, Select, Select, Right, Up, Start | 0 | $80 |

In the Japanese version the last one starts at the boss of the stage.

The check is dead code. In the Japanese version the title loop calls the routine that records the presses ($F4D4) and Start calls the check ($F446). In the American versions the same two routines are still there (Rev 1: recorder $B656, check $B5C8; first version: $B58C and $B4FE, table $B53F), but no jump or call to them was found in any bank. The addresses in the table above are for Rev 1.

### Result: no other codes

The code for invincibility of the Japanese version (MUTEKI) was not found here. The two American versions do not differ in the codes.

Seen in MesenCE (26 December 2026): both American versions, with Up, Left, Left, Right, B, Select, A, Select, Start and with A, B, A, A, A, Up, Down, B, Start on the title screen. The recorder and the check never ran, `$073E` and `$054A` stayed 0. With Rev 1 and the code for stage 6 the game was followed to the first stage. The same test with the Japanese version ran both routines and set `$054A` to 5 and 1.
