# Ice Hockey (J) (disk)

Ice Hockey (Japan).fds

- MD5: 1f292a2d0bdbab53cf95b7d16e848615
- SHA1: 4a72cf239932fc31df56f915cd062c94fa477af1
- SHA256: 1abc7bb36d86e61efc5f20f7ac68a059da9fabfb3ca4bcfbab629d38cb85d5b5

## Secrets

### No goalkeepers

You need two controllers. You can use both secrets in the same game.

1. On the title screen hold **A + B** on both controllers.
2. Press **Start** on controller 1. Both goals are now empty.

Confirmed in the emulator: the game accepts the code. What it does comes from the American version, which has the same code.

### The puck hardly slows down

1. On the menu after the title screen (the choice of teams) hold **A + B** on both controllers.
2. Press **Start** on controller 1.

Confirmed in the emulator: the game accepts the code. What it does comes from reading the game's code.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **from code, compared with the American version, and run in MesenCE.**

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F8`, `$F5`, `$F6`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

File 2 $6515: controller 1 (`$0F`) exactly A+B+Start and controller 2 (`$10`) exactly A+B. Called at $6506 (title, raises `$058F`) and $67E0 (menu, raises `$0590`). See the [American version](../../usa/f-j/ice-hockey.md).

Seen in MesenCE (26 December 2026): `$058F` = 1 after the title code and `$0590` = 1 after the menu code.
