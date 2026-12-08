Free software used by krunner-py-wk
===================================

*(Español: [TERCEROS_es.md](TERCEROS_es.md))*

krunner-py-wk is free software, under the GNU General Public License,
version 3 or later (GPL-3.0-or-later).  It uses the free software and the
free content listed here.  No code of these projects was copied into it.
Licences are given as SPDX identifiers.  All of them allow their use by a
program under the GPL 3.

Libraries
---------

- **Python** and its standard library, with **Tkinter** (for the
  settings window) — Python Software Foundation;
  <https://www.python.org>; PSF-2.0.  Tkinter uses **Tcl/Tk**
  (<https://www.tcl-lang.org>; TCL).
- **dbus-python** — the freedesktop.org D-Bus project;
  <https://gitlab.freedesktop.org/dbus/dbus-python>; MIT.  The runner
  speaks with KRunner through it.
- **PyGObject** — the GNOME project;
  <https://gitlab.gnome.org/GNOME/pygobject>; LGPL-2.1-or-later.  Only
  its GLib main loop is used, for D-Bus.

Programs and content
--------------------

- **py-wk** — Nicolas Vaughan; <https://github.com/nivaca/py-wk>;
  GPL-3.0-or-later.  The runner imports it, to ask Wiktionary and to
  render the entries; its own README lists what py-wk uses.
- **Wiktionary** — the Wikimedia Foundation and Wiktionary's authors;
  <https://en.wiktionary.org>; CC-BY-SA-4.0.  The entries the runner
  shows come from it, through py-wk; the runner only shows them, and the
  action "Open on Wiktionary" opens the page.
- **KRunner** — KDE; <https://invent.kde.org/frameworks/krunner>; LGPL.
  The runner implements KRunner's D-Bus interface `org.kde.krunner1`.
