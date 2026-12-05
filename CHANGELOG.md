# EPICpy Changelog

---

## VERSION: 2026.12.4.1

1. **CHANGED**: Swapped custom launcher code for new pyapplauncher module.

---

## VERSION: 2026.11.18.6

1. **CHANGED**: Big refactor of main_window module. Not complete separation of concerns (that's all coming later), but moved out dialog, simulation, and ui_state code to their own modules.
2. **FIXED**: Fix errors with managing single and grid parameter runs in parallel mode.

---

## VERSION: 2026.11.18.1

1. **ADDED**: Run Settings dialog now features a toggle to either use the standard single string parameter-string, or a multiple parameter setting grid. This grid not only allows creating multiple parameter strings, but each can use a different rule file. Each row can be toggled on or off for partial grid runs.


---

## VERSION: 2026.11.17.15

1. **FIXED**: Fixed 2 ui quirks in the Normal Output Monitor window. Incorrect phase row highlighting, and unbound initial column sizes.

---

## VERSION: 2026.11.17.12

1. **FIXED**: The UI was locking up during parallel runs making it not only hard to stop or do anything else, but to see the status widget indicating the current progress.
2. **FIXED**: The run stop function was not working properly during parallel runs. 


---

## VERSION: 2026.11.17.10

1. **FIXED**: Fixed problems with Help->Tests. Tests now run properly and show expected summary information in default browser. 

---

## VERSION: 2026.11.17.4

1. **FIXED**: Removed incorrect model removal error when loading new model. 
2. **CHANGED**: Making rule errors more explicit in interface by offering colored message on Info Output, as well as raising Normal Output and scrolling to error message.

---

## VERSION: 2026.11.15.7

1. **ADDED**: Added Normal Output Map Tool to Tools Menu.


---

## VERSION: 2026.11.15.3

1. **ADDED**: I finally got around to adding (re-adding) the previously disabled logging facility. Unlike Kieras's app, this does not write while the simulation is running. Instead, it writes after it has finished. This is not as useful for debugging as in his app because if the EPICpy crashes, no log is written. Use the Logging dialog to configure.

---

## VERSION: 2026.11.14.3

1. **FIXED**: Fixed issue with automatic launcher not using app icon consistently. Also, added additional IDE check for vscode

---

## VERSION: 2026.11.14.2

1. **FIXED**: Suppressing QT GBM warning on linux when using x11 instead of wayland. Purely cosmetic.
2. **UPDATED**: Updated Workflow.md with complete workflow I'm using, and using .gitignore to keep temp release message out of versioning.

---

## VERSION: 2026.11.14.1

1. **CHANGED**: Removed multiple unused dependencies
2. **CHANGED**: Removed qtpy abstraction layer in favor of direct pyside6 calls
3. **ADDED**: Added data overwrite/append toggle in Run menu

---

## VERSION: 2026.11.13.2

1. **CHANGED**: bumped minimum python version to Python 3.11 (3.10 is not longer supported).

---

## VERSION: 2026.11.13.1

1. **FIXED**: various graph saving commands were not properly enabled in Stats Window righ-click menu!

---

## VERSION: 2026.6.3.1

1. **FIXED**: pyside6-essentials is no longer sufficient - changed the dep to full pyside6 package.

---

## VERSION: 2026.6.3.1

1. **UPDATE**: Minor api tweaks to be inline with epiclibcpp v0.1.8

---

## VERSION: 2026.3.12.2

1. **FIXED**: EPICpy not properly starting gui on windows 11

---

## VERSION: 2026.3.9.2

1. **FIXED**: EPICpy now supports python version 3.10 to 3.14!

---

## VERSION: 2026.3.9.1

1. **FIXED**: Fixed error in parallel run mode where partial data was not being properly cleaned up.

---

## VERSION: 2026.3.8.1

1. **UPDATED**: Following a reasonable request to do so, I've removed all unused code and other cruft.

---

## VERSION: 2026.3.5.3

1. **FIXED**: Had to rework how html was used with the custom textedit used in Info Output window.

---

## VERSION: 2026.3.5.2

1. **ADDED**: Parallel simulation mode — multiple parameter permutations now run concurrently in separate processes using `ProcessPoolExecutor`, with full isolation of epiclibcpp globals.
2. **ADDED**: Recent Devices menu (MRU list) for quickly reloading previously used devices.
3. **ADDED**: Process Viewer tool under SimTools — timeline visualization of EPIC processor activities based on trace output parsing rules.
4. **ADDED**: New `MemLargeTextView` widget replaces `LargeTextView`, providing a memory-efficient, high-performance custom text renderer for output windows.
5. **ADDED**: `CustomQTextEdit` widget with stream-compatible `write()`/`flush()` methods and custom context menu commands.
6. **ADDED**: Layout manager (`layout_manager.py`) for improved dock-based window arrangement with versioned layout persistence.
7. **ADDED**: Device PyEE bridge (`device_pyee_bridge.py`) to relay `epicpydevicelib` event bus signals (`stats_write`, `background_image`, `progress`) to Qt signals.
8. **ADDED**: New module reloader (`module_reloader.py`) using content+path+mtime hashing for reliable device code hot-reloading.
9. **CHANGED**: Devices now loaded via external `epicpydevicelib` package instead of internal device loading code. Removed internal `localmunch.py` in favor of the `munch` package.
10. **CHANGED**: Main window fully rewritten (`mainwindow.py` → `main_window.py`) — ~1,900-line rewrite with cleaner architecture and improved simulation lifecycle management.
11. **CHANGED**: Simulation engine (`epic_simulation.py`) substantially reworked with improved output handling and parallel mode support.
12. **CHANGED**: All source files renamed from camelCase to snake_case (e.g., `mainwindow.py` → `main_window.py`, `apputils.py` → `app_utils.py`, etc.) for PEP 8 consistency.
13. **CHANGED**: Replaced `fastnumbers` dependency with internal `check_int` utility. Added `pyqtgraph`, `munch`, `epicpydevicelib`, and `psutil` as new dependencies. Added `PySide6-Addons`. Pinned version ranges for `rich`, `networkx`, `graphviz`, and `tomli`.
14. **CHANGED**: Ruff line-length increased from 120 to 130; added import sorting (`I`) to lint rules; `uifiles` directory excluded from linting.
15. **CHANGED**: Removed bundled epiclib shared libraries from `setuptools.package-data` — now fully provided by `epiclibcpp` package.
16. **FIXED**: Fitness tests reworked — snapshot/restore of device config avoids deepcopy of Qt/C++ handles; proper event-loop integration during test runs.
17. **FIXED**: View windows (visual and auditory) updated for improved rendering and consistent behavior.
18. **UPDATED**: Run settings UI updated with additional options.
19. **UPDATED**: Logging and display controls dialogs updated.
20. **FIXED**: Parallel simulation mode toggle now consistently respected -- previously there were some oddities.

---

## VERSION: 2025.10.21.1

1. **ADDED**: Run-Nonstop run mode will run model very quickly without graphical or text updates. Note that when run in this mode, the simulation cannot be paused or resumed.
2. **UPDATED**: In normal run mode with permutated parameter string, graphical and text updates will not be processed until last permutation is run.

---

## VERSION: 2025.10.11.1

1. **ADDED**: Ability to toggle on full trace for exceptions during simulation run.
2. **UPDATED**: Search dialog has more reasonable dimensions and font now matches main gui font.
3. **UPDATED**: Search dialog to now remember prior searches.

---

## VERSION: 2025.10.3.1

1. **UPDATED**: Updated Readme.md with new much simpler install instructions, including expanded Python version support (3.10-3.13) on all platforms.

---

## VERSION: 2025.9.21.2

1. **UPDATED**: Scrolling (vert and horz), selection, and copy work more naturally in output windows. These tradoff a tiny bit of speed.
2. **ADDED**: Search in output windows highlight all matches while also moving to the next (or prev) occurrence.
3. **FIXED**: Find/FindNext/FindPrev key combinations now work and are sensitive to which output window is focused.
4. **FIXED**: Proper setup for debug flag (development)

---

## VERSION: 2025.9.18.1

1. **FIXED**: Problem with search function and line visibility in text view widget.

## VERSION: 2025.9.16.1

1. **FIXED**: Fixed splash screen that was causing crash with non-wayland desktops.

---

## VERSION: 2025.9.10.1

1. **CHANGED**: Internal change to use epliclib from an importable module (epiclibcpp) instead of trying to build and include each version myself. Users may hopefully experience this as more consistent behavior across updates for all operating systems. EPICpy maintainer gets to use github actions to build the entire cross-platform support matrix instead of compiling all variants of epiclib manually.
2. **CHANGED**: EPICpy now supports Python version 3.10-3.13 for all operating systems. However, it is recommended you use this for installation:

```bash
uv tool uninstall epicpy
uv tool install git+https://www.github.com/travisseymour/EPICpy.git --python 3.13
```

3. **CHANGED**: EPICpy 2025.9.10.1+ requires an updated version of the epicpydevice folder (sits alongside your device folders). You can obtain it from an updated copy of the default devices:

```bash
git clone https://www.github.com/travisseymour/EPICpyDevices
```

4. **FIXED**: All issues associated with distributing and unpacking libraries should now be moot.

5. **CHANGED**: Now using ruff for code checking and formatting, the black formatter has been removed from the project requirements.

---

## VERSION: 2025.9.6.1

1. **FIXED**: Module loading on macos MX chips.
2. **CHANGED**: Raw modules now come compressed to save significant harddrive space.

---

## VERSION: 2025.9.3.1

1. **ADDED**: New SimTools Menu item that contains optional ways to view an EPICpy simulation (after running a model). Currently the RuleFlow tool allows you to diagram how rules were sequenced during the most recent simulation run.
2. **FIXED**: Selection of correct epiclib instance on MacOs.

---

## VERSION: 2025.9.1.2

1. **FIXED**: The tests under the Help menu are fixed and re-enabled.

---

## VERSION: 2025.8.30.2

1. **UPDATED**: Added python interpreter name and version to Normal Output Window

---

## VERSION: 2025.8.30.1

1. **UPDATED**: Text outputs are reverted back to regular text-edits, but are faster. Previous solution was fast, but lacked needed functionality.
2. **FIXED**: Upgraded Output_tee class to use direct connections (as it used in c++) instead of sockets, but using threading to avoid blocking.
3. **ADDED**: Support for polars, pyarrow, and fastparquet for more modern stats workflows, but this has not yet been tested.
4. **FIXED**: Issue with device load cursor spinner -- works now.
5. **UPDATED**: After device is loaded, and there is a method called show_output_stats() exists, it will be called. Any errors are suppressed. This way, it can be possible to see the previous fit before you run any new models.
6. **ADDED**: EPICPy can now be installed under python 3.10, 3.11, 3.12, and 3.13 on all operating systems! Python 3.14 will be added after it is released and can be fully tested with EPICpy.
7. **FIXED**: Fixed (so far as I can tell on windows and mac VMs) seg fault on shutdown for mac and windows operating systems.
8. **FIXED**: Strange menu displacement that happened when right-clicking on output windows.

---

## VERSION: 2025.8.16.1

1. **ADDED**: commandline "debug" flag for dev testing. E.g., `epicpy debug`.

## VERSION: 2025.8.15.1

1. **ADDED**: pyarrow and fastparquet to support more efficient data file reads.
2. **CHANGED**: Reorganized location of some internal utilities.
3. **UPDATED**: Using new import apporoach for devices.

---

## VERSION: 2025.5.25.1

1. **ADDED**: Attempt to prevent Linux users from having to deal with xcb/wayland issue.

---

## VERSION: 2025.5.8.1

1. **FIXED**: Device load spinner was too generalized.
2. **ADDED**: On load, EPICpy will let user know if there is a new version and how to upgrade if desired.
3. **FIXED**: When loading a device, file browser will attempt to start in the folder of the most recently loaded device. Otherwise, will default to users home folder.

---

## VERSION: 2025.4.27.1

1. **FIXED**: Error when creating or removing desktop icons on some systems (in particular those without standard gui desktop conventions (e.g., running via wsl on windows)).

---

## VERSION: 2025.4.15.1

1. **FIXED**: Several explicit references to PySide6 (instead of qtpy) caused issues on older versions of MacOS, which required PySide2.

---

## VERSION: 2025.3.24.10

1. **FIXED**: Added app tray icon.

---

## VERSION: 2025.3.24.9

1. **FIXED**: Launcher icon was missing on macos.

---

## VERSION: 2025.3.24.7

1. **FIXED**: Launcher check error on Windows.

---

## VERSION: 2025.3.24.3

1. **FIXED**: Launcher code was using wrong case for Icon.x.

---

## VERSION: 2025.3.24.2

1. **FIXED**: Problems with ui saving.
2. **FIXED**: Problems with test runner.
3. **UPDATED**: Overhauled User Interface. Instead of multiple windows, uses a unified dockable interface.
4. Added code to create app launcher following first load.
5. Allows launcher cleanup via "cleanup" argument on commandline.
6. Added epicpydevice notice to StatsOutput.

---

## VERSION: 2025.3.14.1

1. **FIXED**: Window geometry settings were being ignored on Fedora under GNOME 47.

---

## VERSION: 2025.3.11.2

1. **CHANGED**: Preferring Sans-Serif system font default after issues with monospace rendering on some systems.
2. **FIXED**: Problem with menu access to output window text search functionality (keyboard was already working).

---

## VERSION: 2025.3.5.1

1. **FIXED**: Problem with view background images was fixed.
2. **ADDED**: added ParameterString tool-tip in run-settings dialog.

---

## VERSION: 2025.2.26.4

1. **ADDED**: Ability to copy current line of output window.
2. **FIXED**: Fixed bugs in custom textedit used in output windows.
3. **UPDATE**: Updated device loader to a more secure method.
4. **FIXED**: Started moving broken text boxes.
5. **FIXED**: Remove redundant timer calls.

---

## VERSION: 2025.2.13.5

1. **ADDED**: Due to slow startup on mac and windows, adding splash screen so they at least know the startup worked. If splash doesn't start early enough on those systems, this feature may be removed.
2. **FIXED**: Fixed misc references to pyqt directly, instead of using qtpy
3. **FIXED**: Updated old mac check to better decide between pyside2 and pyside6
4. **PINNED**: Pinned some dependencies to provide max compatability for Python 3.9 and 3.10 on Linux, Windows, and MacOS BigSur to Sonoma+

---

## VERSION: 2025.2.10.1

1. **FIXED**: Fixed some issues with view drawing strategy. Slightly faster, overlap now in one color for light and dark modes.
2. **FIXED**: Restored broken text printing on visual view windows.

---

## VERSION: 2025.2.8.5

1. **CHANGED**: In attempt to restore console output on Windows, I'm altering setup.py to start EPICpy as a console app on Windows only. This change will only take effect on install or re-install.

---

## VERSION: 2025.2.8.4

1. **CHANGED**: Changed stats window to be more content aware and provide context-specific actions text and figures via right-click menu.
2. **FIXED**: Updated dataclass behavior to skip specifying slots=True on Windows because EPICpy must use Python 3.9 on Windows, which does not support this parameter in dataclass initialization.

---

## VERSION: 2025.2.6.4

1. **FIXED**: Fixed several issues with text output skipping lines.

---

## VERSION: 2025.2.6.3

1. **FIXED**: More efficient batching approach to text updates.
2. **FIXED**: Incorrect text generation in test case.
3. **CHANGED**: Temporarily ignoring debug message from epiclib

---

## VERSION: 2025.2.6.2

1. **FIXED**: epiccoder fallback now working on Linux and MacOS (no test on Windows). If config entry "text_editor" is either empty or contains "default" **and** epiccoder has been installed, then epiccoder is used for text and prs editing. Otherwise, EPICpy attempts to launch the sytem default (if set).
2. **CHANGED**: default font family is monospace, not sans-serif
3. **FIXED**: fixed extention fallback when saving stats window content to external file.

---

## VERSION: 2025.2.5.3

1. **CHANGED**: When running external apps to edit simulation text files; a) if app path is set in global config for text, it is used. b) If noting is set, but epiccoder is installed, it is used. c) otherwise, default app for text is called. d) for data file editing, default app is always called.
2. **FIXED**: Removed all emoji and ascii_box for windows due to corresponding issue exporting text from output windows. Will try to recover this functionality on windows shortly.

---

## VERSION: 2025.2.5.2

1. **FIXED**: Encoding error when saving output windows to text on MacOS.
2. **CHANGED**: Better cross os control of font and font size changes across ui.
3. **CHANGED**: Faster lru_cache behavior for flywheel patterns.

---

## VERSION: 2025.1.11.4

1. **FIXED**: There was a syntax error in setup.py, fixed.
2. **CHANGED**: Re-added pingouin to see if this was part of the problem addressed by 2025.1.9.1
3. **FIXED**: Fixed bug rated to issues with older pinned project requirements resulting in tying.Self error.
4. **FIXED**: Issue on older MacOS versions where normal output window context window glitched (exec/exec\_ error).

---

## VERSION: 2025.1.8.5

1. **FIXED**: epiclib library not being copied properly on MacOS and Windows. Using more robust scheme for referencing app resources when packaged.
