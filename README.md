# ft_ncdu

A responsive disk-usage explorer and storage toolkit for Linux, macOS, and
42/1337 workstations. Choose a fast ncurses terminal interface, a Python Tk
desktop interface, or install both.

## Install

```bash
git clone https://github.com/laghzal49/ft_ncdu.git
cd ft_ncdu
# Review install.sh and ft_ncdu/install.sh before running.
bash install.sh
```

The installer asks which interface to install before downloading dependencies
or compiling:

- **TUI**: native C and ncurses, installed as `ft_ncdu-tui`
- **GUI**: Python Tk desktop app, installed as `ft_ncdu-gui`
- **Both**: installs both stable names and asks which one `ft_ncdu` should start

For a non-interactive installation:

```bash
FT_NCDU_MODE=tui bash install.sh
FT_NCDU_MODE=gui bash install.sh
FT_NCDU_MODE=both FT_NCDU_DEFAULT=gui bash install.sh
```

The installer supports apt, dnf, pacman, zypper, apk, and macOS command-line
tools. It installs into `~/.local/bin` and adds that directory to the active
shell profile. It does not run cleaners automatically at login.

## Terminal UI

The TUI adapts from compact `30x10` terminals to wide desktop terminals. It
uses ASCII for content, terminal-native line drawing, reverse-video selection,
and a details panel only when enough space is available.

```bash
ft_ncdu-tui
ft_ncdu-tui /path/to/inspect
```

| Key | Action |
| --- | --- |
| `j`, `k`, arrows | Move selection |
| `PgUp`, `PgDn` | Move by a full visible page |
| `Enter`, `l` | Open directory |
| `h`, Backspace | Open parent |
| `/` | Filter entries |
| `o` | Change sort mode |
| `Space` | Mark an entry |
| `d` | Delete with confirmation |
| `s`, `u` | Move to goinfre or restore |
| `?` | Show all shortcuts |
| `q` | Quit |

## Desktop GUI

The Tk GUI scans in a background thread so the window stays responsive. It
includes directory navigation, search, sortable columns, hidden-file control,
disk-space status, native scrolling, and read-only inspection.

```bash
ft_ncdu-gui
```

The `ft_ncdu` command launches whichever interface was selected as the default
during installation.

## CLI

Start with read-only commands using the installed TUI executable; the
`ft_ncdu` alias can point to either interface.

```bash
ft_ncdu-tui --help
ft_ncdu-tui --report /path
clean42 --dry-run
```

`--heal` and `--bootstrap` modify files or links. Bootstrap attempts to move
supported tool caches and data directories to goinfre and link them back; it
reports conflicts for manual review. Cleanup presets can remove data, including
unused Docker volumes. Check `--dry-run` output and verify paths before cleaning.

## Build and verify

The native build requires a C compiler, make and ncurses development headers
(e.g. `libncurses-dev` on Debian/Ubuntu). The GUI needs Python with Tk support.

```bash
make
bash -n install.sh && bash -n ft_ncdu/install.sh
python3 -m py_compile ft_ncdu/scripts/ft_ncdu_gui.py
python3 tests/test_gui_scanner.py
```

The scanner test uses a temporary tree and does not launch a window or touch
user data. The portability workflow contains additional build and installer
checks for Linux and macOS.

## Source Layout

The application source is in [`ft_ncdu/`](ft_ncdu/). The repository-level
Makefile and installer delegate to that directory.

```bash
make
make norm
make install
```
