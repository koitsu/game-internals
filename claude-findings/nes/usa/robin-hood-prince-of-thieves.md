# Robin Hood - Prince of Thieves (U)

Robin Hood - Prince of Thieves (USA) (Rev 1).nes

- MD5: b419b84314b2c454c64bb363896fc8c6
- SHA1: dcfd9f5651dcda7089adede057a5a46e6051a3ea
- SHA256: 7ee8f73e18c6cfa41348f900a2c09069aa3c4cbc2818ccfdbe599e8edcc8c2ed

Robin Hood - Prince of Thieves (USA).nes

- MD5: badef2dd8ae3291e8dd57eb69a9dffd9
- SHA1: 85ce811f0e233a08a99de19c36e0979eb3701220
- SHA256: 6ba2f690f13a6622bc9fcf960b1a03c389dc25957aa87ef1865d938289565d30

## Secrets

### Hidden version page

Hold exactly **A + B + Select + Start + Up** and press **Reset**. Instead of the title a page appears: "Version: Wed Aug 07/91 AM". Press **A** to go on.

Partly confirmed: the page was seen in the emulator, but only after putting the button value into memory by hand; holding the buttons there gave a slightly different value. On a console you may need a few tries.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C02F, RESET $BFB0, IRQ $FFDB.

Status: **read in the code; tried in MesenCE.**

`$10` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 14 $82A2 reads the controller once at Reset and compares it with $F8.

Bank 14 $AE8F: A + Start in a menu goes to entry $95 through $AD68. What it does was not checked.

### Test notes

The buttons held through Reset gave $7C instead of $F8; why was not found out. With `$10` = $F8 set by hand at $82A2 the page appeared.
