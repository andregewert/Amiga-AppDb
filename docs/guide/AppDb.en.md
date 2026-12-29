# AppDb

AppDb is a directory of the programs you can start under AmigaOS 3.2: what they are called, how to start them and how they appear in menus.

Every program that starts others needs a list of them: a start menu, a dock, a file manager. AppDb is the attempt to provide a **common** directory for all these programs. It consists of small text files, one per program. You can edit it yourself (with a graphical program, with Shell commands or in a text editor), and applications can create their own entries.

This is the manual. If you have just installed AppDb, begin with [First steps](#first-steps).

## Overview

| Program | Purpose |
|---|---|
| AppDb | a commodity: reads the entries, notices changes and gives the finished list to other programs |
| AppDbEditor | adds, changes and deletes entries, see [AppDbEditor](#appdbeditor) |
| AppRun | Shell command: starts programs, adds and deletes entries, see [AppRun](#apprun) |
| AppScan | Shell command: searches drawers for known programs, see [AppScan](#appscan) |

AppDb itself has no window and no menu. You see the list in the programs that use it, for example in BenchBar, a taskbar with a start menu (https://github.com/andregewert/Amiga-BenchBar). But with AppRun AppDb is useful on its own, too: It starts every program by its name, wherever it is.

## What AppDb is not

AppDb is **no package manager** and no database of the installed software. It does not replace a program like Hangar, and it is not meant to:

- It only lists programs that a user starts. Libraries, datatypes, drivers, fonts and other parts of the system do not belong in it.
- AppDb does not know which files and which version belong to a program, or what else it needs.
- It does not install, update or remove anything. Deleting an entry does not delete the program, and a program without an entry may be installed all the same.

The two go well together, though: A package manager can create entries for AppDb **in addition** to its own database, see [For package managers](#for-package-managers).

## Installation

AmigaOS 3.2 is required. AppDb should also work with AmigaOS 3.9, but that is not tested; reports are welcome.

Start the script `Install`. It asks a few questions and shows what goes where before anything is copied. At the end it offers to search your drawers for known programs and to enter them.

| Part | Place |
|---|---|
| AppDb, AppRun, AppScan | `C:` |
| KnownPrograms | `S:` |
| AppDbEditor | `SYS:Tools` |
| Catalogs | `LOCALE:Catalogs` |
| This manual | `LOCALE:Help` |
| Entries of the programs | `SYS:S/Applications` |
| Icon for the automatic start, if wanted | `SYS:WBStartup` |

These places are fixed, because all programs should use the same AppDb. BenchBar installs AppDb there, too. A newer version is never replaced by an older one. When you install a new version, entries that exist already are kept.

### Starting and quitting

Many programs that need AppDb start it themselves, for example BenchBar and AppRun. For ARexx scripts and all others it best runs from the start of the Workbench on. For that the installer puts an icon into `SYS:WBStartup` if you like, whose default tool is `C:AppDb`. Drag it out if you do not want the automatic start any more.

By hand it is started in the Shell:

```
Run >NIL: AppDb
```

AppDb runs only once; a second start ends without a message. To quit, use Exchange or `AppDb QUIT`. All options are described in [The command AppDb](#the-command-appdb).

### First steps

AppDb already comes with entries for all relevant programs of AmigaOS 3.2.
The following Shell commands add more programs, here from `Work:`

```
AppScan Work: LIST
AppScan Work:
AppRun LIST
AppRun MultiView
```

- The first line shows which known programs are found, the second enters them.
- The third lists all programs, the fourth starts one of them.
- What AppScan does not know you drag as an icon into the window of [AppDbEditor](#appdbeditor).

## AppDbEditor

AppDbEditor shows all entries as a tree of categories. In the menus it is called "Applications" and is found among the settings. This is how to add a program:

- Drag the icon of a program from the Workbench onto the window, or choose "Add...".
- Enter a name and a category, done. All programs that use AppDb are told at once.

Icons of projects work as well, the Workbench opens them with their default tool. An icon that is dropped on the row "Icon" of the dialog becomes the picture of the entry.

| Field | Meaning |
|---|---|
| Name | the name in the menus |
| Command | the program with its arguments; paths with spaces in quotes |
| Icon | another picture than that of the program: an icon or a picture for which there is a datatype |
| Category | the submenu |
| Start | like from its icon or as a command; "Automatic" is right in most cases |
| In a console window | for programs that print something |
| Show in the menu | without the check mark the entry is still known, but it is in no menu |
| Show in the quick launch area | for programs that have one, for example an icon in the bar of BenchBar |

The column "Note" says why an entry is in no menu: hidden, not installed or faulty. "Delete..." only removes the entry, not the program.

`AppDbEditor <path>` edits another drawer than `SYS:S/Applications`. The entries are simple text files, see [Desktop files](#desktop-files).

### Finding programs

"Find programs..." in AppDbEditor searches a drawer or a disk with all drawers in it for known programs that have no entry yet. Those with a check mark are entered. The Shell command [AppScan](#appscan) does the same; both use the list [KnownPrograms](#knownprograms).

## Commands for the Shell

AppRun and AppScan give return codes: 0 for success, 5 for "nothing done", 10 for an error.

### AppRun

Starts programs by their names and adds or deletes entries. It starts AppDb if necessary, but not with `NOSTART`.

| Command | Effect |
|---|---|
| `AppRun <name>` | starts a program; the name is that of the desktop file without `.desktop` or the displayed one |
| `AppRun LIST` | lists all programs: name of the file and displayed name |
| `AppRun LIST CATEGORY Graphics` | only one category |
| `AppRun LIST FULL` | with program file, categories and comment |
| `AppRun REGISTER <path>` | adds a program, or a project with an icon, to the list |
| `AppRun REGISTER <path> NAME <name> CATEGORY <category>` | the same with a name and a [category](#categories) |
| `AppRun REGISTER <path> REPLACE` | makes an existing entry anew; everything else in its file is lost |
| `AppRun UNREGISTER <name>` | deletes an entry, the program itself stays; the name as above or the path of the program |
| `AppRun RESCAN` | reads the desktop files again |

`REGISTER` without `NAME` uses the name of the file, without `CATEGORY` the category "Other". Names and paths with spaces go in quotes.

Return code 5 means: there is no such program or entry, or `REGISTER` has found an entry and left it alone. If several entries fit for `UNREGISTER`, they are only listed (10).

### AppScan

Searches drawers, and all drawers in them, for known programs with an icon and enters those that have no entry yet. Of several copies only the topmost one counts.

| Command | Effect |
|---|---|
| `AppScan <drawer> [<drawer> ...]` | enters the programs |
| `AppScan <drawer> LIST` | only shows what would be entered |
| `AppScan <drawer> UNKNOWN` | prints programs that are neither known nor entered, as lines for the list |
| `AppScan <drawer> DATABASE <file>[,<file> ...]` | uses these lists instead of the usual ones |

Return code 5 means that a drawer could not be read, or Ctrl-C.

### KnownPrograms

The list of known programs is a text file beside the programs or in `S:`, one program per line: name of the file, category and, if wanted, another displayed name.

Your own lines go into `KnownPrograms.user` in the same place. They have priority, and updates do not touch them.

```
; comment
IBrowse;Internet
PPaint;Graphics;Personal Paint
MUI/MUI;Settings
Demos/#?;-
```

The name may be an AmigaDOS pattern. Drawers before it have to fit, too. `-` stands for programs that are never entered.

Is a well-known program missing in the list that comes along? Send me the line that `AppScan <drawer> UNKNOWN` prints for it, and it will be added.

### The command AppDb

Without an option it starts the commodity, the other options are for the running one. `CHECK` also works without it.

| Command | Effect |
|---|---|
| `Run >NIL: AppDb [DRAWER <path>]` | start, with another drawer if wanted |
| `AppDb RESCAN` | read the files again, if the file system does not report changes |
| `AppDb CHECK` | list faulty desktop files |
| `AppDb QUIT` | quit |

## Desktop files

Every entry is a small text file in `SYS:S/Applications` with the ending `.desktop`. The format is that of the freedesktop.org standard, which Linux desktops use, with a few additions for the Amiga.

```
[Desktop Entry]
Type=Application
Name=Clock
Name[deutsch]=Uhr
Exec=SYS:Utilities/Clock
Categories=Utility;
```

The files are ISO-8859-1, not UTF-8. AppDb notices when a file is added, changed or deleted, and tells the other programs at once. `AppDb CHECK` finds mistakes.

Entries for the programs of AmigaOS 3.2 come along. If a program is not installed, its entry does not appear anywhere.

### Keys of desktop files

`Type`, `Name` and `Exec` are necessary, everything else is optional.

| Key | Meaning |
|---|---|
| `Type` | always `Application` |
| `Name`, `GenericName`, `Comment` | name, kind and description of the program; translated with the name of the language as in Locale: `Name[deutsch]` |
| `Exec` | program with arguments; what contains spaces goes in quotes |
| `TryExec` | the entry is only shown if this file exists; without quotes |
| `Icon` | icon or picture for which there is a datatype, else the icon of the program; without a volume relative to the drawer of the desktop files |
| `Categories` | see [Categories](#categories) |
| `MimeType` | types of files the program can open, like `image/png;`; for file managers |
| `Path` | current directory for a start as a command, else the drawer of the program |
| `Terminal` | `true`: start in a console window |
| `NoDisplay` | `true`: not in menus, but known otherwise |
| `Hidden` | `true`: ignore the file completely |
| `StartupWMClass` | name of the process that opens the windows, if it is not that of the program; so that a taskbar finds the icon for the window |
| `X-Amiga-WindowTitle` | AmigaDOS pattern for the titles of the windows, if the name does not help |
| `X-Amiga-Launch` | `Workbench`: like a double click (tooltypes, stack of the icon, no arguments); `Shell`: as a command. Without it: Workbench, if the program has an icon and `Exec` no arguments |
| `X-Amiga-QuickLaunch` | `true`: in the quick launch area |
| `X-Amiga-QuickLaunchPosition` | place there, from 1 on; without it at the end |

All details are in [Desktop entries on AmigaOS](../DesktopEntries.md), as AmigaGuide in `DesktopEntries.guide`.

### Categories

A file may name several categories, separated by `;`. The first one of them that is in this table decides about the submenu. Without any the program is in "Other".

| Category | Submenu |
|---|---|
| `Utility` | Accessories |
| `Development` | Development |
| `Education` | Education |
| `Game` | Games |
| `Graphics` | Graphics |
| `Network` | Internet |
| `Office` | Office |
| `Science` | Science |
| `AudioVideo` | Sound & Video |
| `System` | System |
| `Settings` | Preferences |

AppRun and the list KnownPrograms also understand the names in the second column and `Other`.

## ARexx

The port of AppDb is called `APPDB`. `RC` is 0 for success, 5 if there is no such program, and 10 for other errors.

| Command | Effect |
|---|---|
| `LIST` | names of all desktop files without `.desktop` in `RESULT`, one per line |
| `LIST <stem>` | sets `<stem>COUNT` and, from 0 on, `ID`, `NAME`, `COMMENT`, `PROGRAM`, `CATEGORIES` and `CATEGORY` (the [category](#categories) that counts) of each program |
| `LAUNCH <name>` | starts a program; the name is that of the desktop file without `.desktop` |
| `RESCAN` | reads the desktop files again |
| `VERSION` | version of the interface in `RESULT`, 1 at present |
| `QUIT` | ends AppDb |

```
/* all programs */
ADDRESS APPDB
LIST apps.
DO i = 0 TO apps.COUNT - 1
   SAY apps.i.ID '-' apps.i.NAME
END
LAUNCH 'Clock'
```

A bigger example is `AppMenu.rexx` in the drawer `Developer/Examples` of the archive: It shows the programs of a category and starts the chosen one.

## For developers

AppDb is made for other programs. There are two things you can do: enter your program when it is installed, or use the list in your program.

### Entering your program

The menus show what is in `SYS:S/Applications`. A program has two ways to get there.

**Write the desktop file yourself.** That is the best way: you decide about name, translations, description and category, and it also works if AppDb is installed later. This part of an Installer script does it; `#dest` is the drawer of your program:

```
(if (= (exists "SYS:S/Applications") 0)
    (makedir "SYS:S/Applications"))
(textfile
    (dest "SYS:S/Applications/MyProgram.desktop")
    (append (cat
        "[Desktop Entry]\n"
        "Type=Application\n"
        "Name=MyProgram\n"
        "Comment=Paints pictures\n"
        "Comment[deutsch]=Malt Bilder\n"
        "Exec=\"" (tackon #dest "MyProgram") "\"\n"
        "TryExec=" (tackon #dest "MyProgram") "\n"
        "Categories=Graphics;\n")))
```

**Let AppRun do it.** One line in a script or at the end of an installation, if AppRun is there:

```
AppRun REGISTER Work:MyProgram/MyProgram CATEGORY Graphics
```

An entry that exists is kept, because the user may have changed it. When your program is removed, delete its desktop file, too, for example with `AppRun UNREGISTER MyProgram`. All keys are listed in [Keys of desktop files](#keys-of-desktop-files).

### For package managers

A package manager knows what it has installed and where. It is a good idea if it creates entries for AppDb besides its own database, preferably as an option: Then every new program is in all menus at once. AppDb need not be installed for that, writing the desktop files is enough.

- **When installing**, every program of the package that a user starts gets a desktop file. Packages with nothing but libraries or other parts of the system get none.
- **When updating**, an existing file stays as it is, because the user may have changed it. It only has to be adapted if the program is in another place now.
- **When removing**, it deletes the files it has created.

This does not replace its own database: Versions, files and dependencies do not belong in desktop files.

### Using the list

AppDb gives every program the sorted list of the applications that can be started, with translated names, icons, categories and command lines. It starts them, with files if you like, and tells you when something has changed.

Everything you need is in the drawer `Developer` of the archive. Your program compiles one more file, `appdb_client.c`, and calls a few functions:

```
const AppList *apps = appdb_get(1UL << sigbit);
if (apps) {
    for (i = 0; i < apps->count; i++)
        Printf("%s\n", (LONG)apps->entry[i]->name);
    appdb_launch("Clock");
    appdb_unsubscribe();
    appdb_release(apps);
}
```

- The list never changes while your program uses it. The signal tells that there is a new one; `appdb_get()` gets it then.
- Before its end every task calls `appdb_unsubscribe()` and gives its lists back with `appdb_release()`.
- If AppDb is not running, `appdb_get()` returns `NULL`. `appdb_start()` starts it, from the drawer of your program or from `C:`. So you may ship AppDb with your program. It is best installed to `C:`, but never over a newer version.
- Programs compiled today will work with every later AppDb, because the interface is only extended.

All functions and the fields of the list are described in `AppDb-API.guide`. `AppList.c` is a complete example: It shows the list and waits for changes if you like. Everything is under the MIT License and may be used in your own programs, commercial ones, too.

## If something does not work

- **A program is missing in the menus.** AppDbEditor gives the reason in the column "Note", `AppDb CHECK` in the Shell.
- **A program on a removable disk or a network volume is missing.** It could not be reached when AppDb read the entries. `AppDb RESCAN` reads them again.
- **Changes only appear after a restart.** The file system does not report them. `AppDb RESCAN` helps here, too.
- **Accented letters are wrong.** The file was saved as UTF-8, it has to be ISO-8859-1.
- **"AppDb is not running."** It is missing in `C:`, or it was ended and the program does not start it itself.

## Author and license

André Gewert, Elisenstraße 4, 23554 Lübeck, Germany

agewert@ubergeek.de, https://www.ubergeek.de

If you like this software and want to say thank you or support me, please send a postcard to the address above.

Most of the code was written with Claude Code (Anthropic). Concept, decisions and tests on the Amiga: André Gewert.

AppDb is released under the MIT License, see the file `LICENSE`. The sources are in the archive and at https://github.com/andregewert/Amiga-AppDb.
