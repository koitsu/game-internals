# Moai-kun (J)

Moai-kun (Japan).nes

- MD5: 61ce9019cb8e94dbe160024d33e6ceb8
- SHA1: 5cb692af3b847ea9b169359c1f8cafbe4d3b43a4
- SHA256: 64867e837925daed9826487d0568c861d66817b7904149534fdc6ba319a376d3

## Secrets

### Stages that do not exist

The game has 56 stages, and it gives passwords up to stage 53. But it also takes two passwords for later ones.

1. On the title go to CONTINUE with **Select** and press **Start**.
2. Enter **919891** for stage 57 or **999999** for stage 61. **Left** and **Right** choose the place, **Up** and **Down** change the number.
3. Press **Start**.

Because two bits of each number are free, other passwords lead there too.

The game says STAGE 57 or STAGE 61 and shows a stage of blocks thrown together at random. Both look the same.

Confirmed: tried in the emulator. We did not try to finish them. By the code, whoever finishes one sees the ending.

For comparison, **198919** is the normal password of stage 53.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $807C, RESET $8004, IRQ $80CF.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. All 16 possible values of the password were looked at in the code; no other one is special.

Pad routine: the controllers are read at bank 0 $8186. It reads twice (`$00`, `$02`) and compares. New presses are in `$F4` and `$F8`, held buttons in `$F6`; controller 2 is read into `$F5`, `$F7` and `$F9`, but no use of these was found.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The comparison that the script found belongs to the fading of the colours, not to a name.

### The passwords

- Bank 1 $C578 takes the six digits `$52`-`$57` (0 to 15) apart with the table $C5DC. Bits 0 and 3 give the same number of four bits three times; the middle bits are a checksum (their sum must be 0 in its last two bits). The stage `$3C` is 4 times the number, plus 1. There is no limit, so 14 and 15 give stages 57 and 61.
- The addresses of the stages are at bank 1 $D82F. The list ends with stage 56; after it there are only filling bytes, so both stages are read from $9090, in the middle of the program. Bank 0 $8BBE counts the stage up, and from 57 ($39) on goes to the ending.
- Bank 0 $8BA1 counts the stage down (from 1 to 56). No way to it was found; it is probably a rest of a stage choice of the makers.

Seen in MesenCE (31 December 2026): 919891: `$3C` = $39, STAGE 57; 999999: `$3C` = $3D, STAGE 61; both with the same disorderly stage. Control runs: 198919: `$3C` = $35, STAGE 53, a proper stage; 198929: refused.
