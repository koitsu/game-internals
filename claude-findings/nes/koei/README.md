# Koei's NES and Famicom engine: summary

This folder holds everything about the reverse engineering of the engine in Koei's NES and Famicom games: what was found (the pages) and the tools for it
(the Python scripts). It is not a list of secrets. The secrets of each game are in its own write-up; the list of games in [README-script.md](README-script.md#the-games) links to them.

## In short

- Most of each game is not 6502 code. It is written in a script language of Koei's own, for a small machine with two registers and a stack. All 22 games (27 ROM images) have the same machine.
- A script asks the 6502 code for drawing, buttons, music and so on through numbered **system functions**. Their numbers differ: there are six groups of games.
- The newer games use the MMC5 chip, the older ones the MMC1. There are two versions of the interpreter, six of the system code and four of the music program.
- Suikoden - Tenmei no Chikai (J) is the reference. It was read first and most deeply, and the other games are compared with it.

## The pages

| Page | What is in it | Games |
|---|---|---|
| [README-script.md](README-script.md) | The script language: the machine, all instructions, mistakes in the interpreter, how to read a routine with if and while, the table of Suikoden's system functions, the addresses in every game, and how to find button checks | all |
| [README-system.md](README-system.md) | The system functions of every game, in six groups, with their numbers and arguments | all |
| [README-6502.md](README-6502.md) | The 6502 code below the scripts: Reset, NMI, screen, split screen, banks, random numbers, sound and the music format, memory | Suikoden |
| [README-library.md](README-library.md) | Names for the shared script routines: text, messages, questions, screen, calculating, people and regions; their addresses in the other games | all (people, regions and battles: Suikoden and Bandit Kings) |
| [README-games.md](README-games.md) | The routines that only one pair of games has: people, regions, ships, companies, windows, maps, with their addresses | all except Suikoden |
| [README-versions.md](README-versions.md) | Which version of the engine each game has, what changed, and in which order the versions probably came | all |
| [README-data.md](README-data.md) | Data formats: text, kanji, pictures, portraits, records, title pictures and maps, saved games. Suikoden in depth, then a chapter with tables for the other games | all |

Start with README-script.md. To look for secrets in a Koei game, its last section, "Finding button checks in a Koei game", is enough.

## The Python scripts

Run them from this folder, for example `python koei.py "Suikoden" funcs`; they find the project folder (`roms/`, `tools/`, `work/`) by themselves, so any other folder works too. The pictures and lists that they make go to `work/koei/` in the project folder. With `--help` a script explains its options; the same text is at the top of the file (`koeisim.py`, `koeitest.py` and `koeirun.py` have no options; `koeinames.py` has only `games`, `pairs` and `check`).
"Emulator" means that it starts the project's MesenCE by itself.

**All names are in one file, `koeinames.json`**: what each name means, the system functions, and for each ROM image the file name, MD5, SHA1, SHA256 and the addresses. The file explains itself at the top. To add or correct a name, change the `read` part of that game and run `koeimatch.py`; it finds the routine in the other games and only changes the `found` parts. `koeinames.py check` looks for mistakes.

**Reading scripts**

| Script | What it does |
|---|---|
| `koei.py` | The disassembler for the script language: lists routines, prints them (in full, on few lines, or with if, while and switch: `code`), and finds instructions. It also finds the ROM files. The other scripts use it. It also shows the names of the shared routines |
| `koeiblocks.py` | Turns the jumps of a routine into if, else, while, do, loop and switch, for `koei.py code`. Run by itself it checks all routines of all games against the ROMs |
| `koeifields.py` | Follows the addresses of records through the scripts and lists, for each byte of a record, which routine reads, changes, compares or prints it. `tables`, `fields ROM ADDRESS`, `uses ROM ADDRESS BYTE` |
| `koeiscreen.py` | Draws what a game draws, without an emulator: `start` (from Reset to the first menus), `pictures` (all pictures with a fixed address), `run` (one routine); `test` compares the start with MesenCE. `-z N` enlarges |
| `koeipad.py` | Finds every script place of a game that asks for the buttons, and shows what is done with them |
| `koeigaps.py` | Checks that all routines decode from end to end, in all 27 ROM images |
| `koeilib.py` | Lists the shared routines in the last two banks of a game, with who calls them |
| `koeinames.py` | Reads `koeinames.json` for all the scripts, by the checksums of the ROM. Prints the tables of README-library.md (alone and with `games`) and README-games.md (`pairs`); `check` compares the checksums and looks for mistakes |
| `koeimatch.py` | Finds the named routines in all other games by their code, and writes the addresses into `koeinames.json` |

**Reading 6502 code, data and music**

| Script | What it does |
|---|---|
| `koeisysmap.py` | Finds the system functions of every game, compares them, and prints their 6502 code |
| `koeidata.py` | Reads Suikoden's texts, kanji, portraits, people, regions, scenarios and saved games |
| `koeiformats.py` | Reads the same things from all 22 games: `texts`, `records` (tables of names), `faces` (draws all portraits as a picture), `save` (checks a save file) |
| `koeirun.py` | Runs any routine of any Koei game in Python, without an emulator, and writes down what it would draw. Used by `koeiformats.py` |
| `koeiversions.py` | Tells the version of each part of the engine in a ROM (`table`), and how much code the games share (`shared`). `test` tries three differences in the emulator |
| `koeimusic.py` | Lists the songs and tracks of the MMC5 games that have the same music program as Suikoden |

**Testing**

| Script | What it does | Emulator |
|---|---|---|
| `koeisim.py` | A model of the script machine in Python, used by `koeibench.py` | no |
| `koeibench.py` | Runs small scripts on a game's real interpreter and compares them with the model | yes |
| `koeitest.py` | The test machine for the four scripts below: runs a script of our own in a game and logs memory, pictures and time | yes |
| `koeisys.py` | Calls the system functions: those of Suikoden in depth, and with `games` those of all games, compared with the code | yes |
| `koeilibtest.py` | Tests the shared routines and data formats of Suikoden, and with `games` the named routines of the other games | yes |
| `koeidatatest.py` | Compares texts and portraits of all games with what `koeirun.py` says (`screen`), does the same with records filled with known numbers (`records`, 24 screens in 12 ROM images) and with the hidden rule of Gemfire and Royal Blood (`events`, 24 runs), and tries saving, loading and damaged saved games in 20 games (`save`) | yes |
| `koeibattle.py` | Sets up a battle in Bandit Kings, Suikoden, Daikoukai Jidai and Uncharted Waters and tries the button that hides the units or shows the numbers of the ships (14 checks) | yes |

## How far it is

| Part | State |
|---|---|
| Instructions | done: all tested in the emulator, in all 27 ROM images |
| System functions | done: all read in every game, and tried in all 27 ROM images (Reset only in Suikoden) |
| The rest of the 6502 code | done for Suikoden; compared with the other games, where only the differences between related games were read |
| Names of routines | done for the last two banks of all games: 30 to 66 names of the library in each game (267 in Bandit Kings), and 38 to 123 that only it and its sister have. Suikoden's banks $F0 and $E2 are done too, and the part of its battle program that they use. The routines in the other banks of all games have no name |
| Data formats | done for Suikoden, except a few bytes in the records. In the other games: texts, portraits, names, saved games, title pictures and maps are read, and samples tested. The bytes of the records are named in all games, except some switches: these are marked "open" in the table, and names that are only our reading have a (*) |
| Versions of the engine | done: all parts compared in all 27 ROM images, three differences tried in the emulator. The order of the versions is partly a conclusion |
| A better `koei.py` (names of routines; if, loop and switch structure) | done in all 27 ROM images, and checked against every jump |
