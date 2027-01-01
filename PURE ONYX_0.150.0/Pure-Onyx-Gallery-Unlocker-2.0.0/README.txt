PURE ONYX GALLERY UNLOCKER 2.0.0
================================

Adds every Surveillance Disk in Pure Onyx to your save, so the
gallery shows all of them. Fan-made. Not by Eromancer.


QUICK START
-----------

1. Close Pure Onyx.
2. Right-click the zip, choose "Extract All...", then open the
   folder that comes out.
3. Double-click "Pure Onyx Gallery Unlocker.exe".
4. It finds the game and your save by itself and shows how many
   disks are missing. Click UNLOCK, then UNLOCK NOW.
   Only want some of them? Open CHOOSE DISKS instead.
5. Start the game and open the gallery.

Most people can stop reading here. The source folder is only for
people who want to run the Python code themselves.

Windows may show a blue box: "Windows protected your PC". It does
that for new programs that aren't signed with a paid certificate.
Click "More info", then "Run anyway".


CHOOSING DISKS
--------------

CHOOSE DISKS lists every disk per character. Click a character to
open it, and each of its disks says UNLOCKED or LOCKED. Tick the
ones you want, then click UNLOCK SELECTED or LOCK SELECTED. The box
in front of a character ticks all of its disks at once.

UNLOCK ALL and LOCK ALL change every disk in one go. Locking takes
a disk out of the in-game gallery until you unlock it again.
Nothing is written before you confirm, and every change makes a
backup first (see UNDO).


WHERE TO PUT IT
---------------

Anywhere. Desktop, Downloads, the game folder: it doesn't matter.
The tool reads the log Pure Onyx writes each time it starts, and
that log says where the game is installed. So if you've never
started the game on this PC, start it once first.


IF THE GAME OR THE SAVE ISN'T FOUND
-----------------------------------

The red side then says "PURE ONYX WASN'T FOUND". Click PICK GAME
FOLDER and choose the folder with pure-onyx.exe in it. The
pure-onyx_Data folder inside it works too.

To type it instead, open GAME AND SAVE, click PASTE A PATH and
paste the folder, or the full path of pure-onyx.exe. Quotes around
it and a backslash at the end are fine.

Your save normally lives here:

    %USERPROFILE%\AppData\LocalLow\Eromancer\pure-onyx\Saves

Pure Onyx only writes that save after a few minutes of play. If
there's none yet, the tool offers CREATE A SAVE. After asking, it
writes a fresh save there with nothing unlocked, and the game uses
it the next time it starts. You can also pick a save by hand under
GAME AND SAVE.

Whatever you pick is remembered, so you only do this once.


UNDO
----

Before every change the tool copies your save next to itself,
named like this:

    Persistent2.save.20260927-140355.bak

Right after a change there's an UNDO button. Later on, open
BACKUPS and click RESTORE next to the one you want. A restore
backs up your current save first, so it can be undone the same
way.

Backups are never deleted. Clear out old .bak files yourself
whenever you like.


AFTER A GAME UPDATE
-------------------

Run the tool again. It reads the disk list from the game files
whenever they change, so disks added in an update show up without
a new version of the tool.

Should an update rename the disk list inside the game files, or
the gallery list inside your save, the tool follows the disks your
save already has to find them again. If even that fails, it stops
before touching your save and says so.


PROBLEMS
--------

"Pure Onyx is running"
    Close the game completely. It rewrites its save when it quits
    and would wipe out the change. The note disappears once the
    game is closed. CHECK AGAIN looks right away.

The gallery looks the same as before
    The game was open while the tool wrote the save. Close it and
    unlock again.

The window doesn't open, or a message mentions WebView2
    The window is drawn by Microsoft Edge WebView2. Windows 11
    has it built in. On Windows 10, install it from
        https://go.microsoft.com/fwlink/p/?LinkId=2124703
    then start the tool again.

My antivirus blocked or deleted the exe
    Single-file programs built from Python get flagged by some
    antivirus products even when they're harmless. The source
    folder holds the same program as plain Python code; see
    RUNNING FROM SOURCE.

Anything else
    Click COPY LOG, paste it into the forum thread and say what
    you did. Paths inside your user folder show up in the log as
    %USERPROFILE%, so your Windows user name isn't in it.


WHAT IT CHANGES ON YOUR PC
--------------------------

Your save
    The disks you unlock get added to its gallery list, the ones
    you lock get taken out. Everything else stays as it was. If
    there's no save yet and you say so, the tool creates one.

A backup next to the save
    One per change, as described under UNDO.

%LOCALAPPDATA%\PureOnyxGalleryUnlocker
    The folders you picked, a copy of the disk list so later starts
    skip the scan, and the last 10 log files.

No game file is touched. The tool doesn't download or send
anything.


RUNNING FROM SOURCE
-------------------

The source folder holds the program's own files, the same ones the
exe is built from. To run them with Python instead:

1. Install 64-bit Python, any version from 3.10 to 3.14, from
       https://www.python.org/downloads/windows/
2. Open a Command Prompt in the source folder and run:

       py -m pip install -r requirements.txt
       py main.py

The first command downloads the libraries the program needs, so it
needs the internet once. After that, py main.py opens the window.


COMMAND LINE
------------

For people who'd rather type. Open a Command Prompt in the tool's
folder, then:

    start /wait "" "Pure Onyx Gallery Unlocker.exe" --dry-run

The exe is a windowed program, and "start /wait" keeps cmd from
running ahead of it. For the same reason the exe never asks yes
or no; add --yes to let it write.

From source, inside the source folder:

    py main.py --dry-run

Options:

    --dry-run         show what would be added, change nothing
    -y, --yes         write without asking
    --game PATH       the Pure Onyx folder, for this run only
    --save PATH       the save file or its folder, for this run only
    --new-save        create a fresh save first if there's none yet
    --list-backups    list the backups of your save
    --restore NAME    put a backup back ("latest" is the newest)
