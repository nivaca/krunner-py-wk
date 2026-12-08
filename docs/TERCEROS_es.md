Software libre que usa krunner-py-wk
====================================

*(English: [THIRD-PARTY.md](THIRD-PARTY.md))*

krunner-py-wk es software libre, bajo la Licencia Pública General de GNU,
versión 3 o posterior (GPL-3.0-or-later).  Usa el software y el contenido
libres de esta lista.  No se copió en él código de ninguno de estos
proyectos.  Las licencias van con sus identificadores SPDX, y todas
permiten que las use un programa bajo la GPL 3.

Bibliotecas
-----------

- **Python** y su biblioteca estándar, con **Tkinter** (para la ventana
  de ajustes) — Python Software Foundation; <https://www.python.org>;
  PSF-2.0.  Tkinter usa **Tcl/Tk** (<https://www.tcl-lang.org>; TCL).
- **dbus-python** — el proyecto D-Bus de freedesktop.org;
  <https://gitlab.freedesktop.org/dbus/dbus-python>; MIT.  Con ella el
  runner habla con KRunner.
- **PyGObject** — el proyecto GNOME;
  <https://gitlab.gnome.org/GNOME/pygobject>; LGPL-2.1-or-later.  Solo se
  usa su ciclo principal de GLib, para D-Bus.

Programas y contenido
---------------------

- **py-wk** — Nicolas Vaughan; <https://github.com/nivaca/py-wk>;
  GPL-3.0-or-later.  El runner lo importa para consultar Wiktionary y
  presentar las entradas; su propio README dice qué usa py-wk.
- **Wiktionary** — la Fundación Wikimedia y los autores de Wiktionary;
  <https://en.wiktionary.org>; CC-BY-SA-4.0.  Las entradas que muestra el
  runner vienen de allí, por medio de py-wk; el runner solo las muestra,
  y la acción «Open on Wiktionary» abre la página.
- **KRunner** — KDE; <https://invent.kde.org/frameworks/krunner>; LGPL.
  El runner implementa la interfaz de D-Bus `org.kde.krunner1` de
  KRunner.
