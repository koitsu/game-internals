# Family Circuit '91 (J)

Family Circuit '91 (Japan) (En).nes

- MD5: 663858f282a83a72e00b455e10cc66ee
- SHA1: 89a79a601b8e900378035cb54248843eee24aafc
- SHA256: 073905b9f2b8efd6f6a2560fe486e10fb61ac081d094b9d6c90296abeb44383a

## Secrets

### Two hidden courses

- **SELECT COURSE:** put the cursor on LONG RUN, hold **Select** and press **A**. You drive the old LONG RUN.
- **SELECT COURSE:** put the cursor on FRANCE, hold **Select** and press **A**. You drive another FRANCE.
- **ENDURANCE RACE:** put the cursor on the last course, LONG RUN 50, hold **Select** and press **A** for OLD LONG RUN.

Confirmed in the emulator for LONG RUN. The other two come from reading the game's code.

### Delete saved data

On some screens **B + Select** with **A**, or **Select** with **B**, deletes an entry. Be careful with these buttons.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 210, 32x16K PRG, 16x8K CHR. NMI $FC99, RESET $FC00, IRQ $FC00.

Status: **from code; one course was run in MesenCE.**

Pad routine: the controllers are read at bank 31 $E81D, bank 31 $FF47. Buttons in `$13`, `$10`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 30 $B13D: `$10` with $A0 (A + Select), cursor `$BE` = $0A gives course `$50` = $19, $0E gives $18. Bank 29 $8C42: `$21` = 9 becomes $0A. Deleting: 26 $8308 and 27 $80D0.

Seen in MesenCE (26 December 2026): on LONG RUN, A alone gave `$50` = $15, with Select held $19, and the race began.
