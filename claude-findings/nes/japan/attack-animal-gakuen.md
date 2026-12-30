# Attack Animal Gakuen (J)

Attack Animal Gakuen (Japan) (Famicom 3D System).nes

- MD5: 02c66932c3e5b69fe5c5ade0363545fa
- SHA1: 9a325a10565d3edde94da0a6504b5e4df5d0d0aa
- SHA256: a93012ce538049a03fe375e2240793992034ae04830daff702494fa08ec0f904

## Secrets

### Stage select

You need two controllers.

1. On the title screen hold **A** on controller 1 and press **Start**. You begin at stage 2.
2. For another stage do this first: on **controller 2** hold exactly **Down + Left** and press **B**. After switching on, 1 press gives stage 3, 2 presses stage 4, 3 presses stage 5 and 4 presses stage 6.

After a game over the counting begins again: press **B** once more than the number of the stage.

Confirmed: stage 2 was tried in the emulator. The other stages come from reading the code.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C0C7, RESET $C008, IRQ $C008.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$1B` held; controller 2 `$1F` held, `$22` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$D70F raises `$04E4` (8 goes back to 2). $D72D/$D73C store `$04E4` - 1 as the stage `$030F`. `$04E4` is 3 after power-on and 0 after a game over.

Leftover: a memory viewer on controller 2 ($C68B-$C75F) that needs bit 7 of `$30`; nothing sets it.

Seen in MesenCE: the start at stage 2.
