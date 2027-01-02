krunner-py-wk
=============

Version 1.3.1.  (Up to 1.0.1 it was called krunner-py-wtk, with the prefix
`wtk`; see "Installing" to move to it.)

[py-wk](https://github.com/nivaca/py-wk), the English Wiktionary, in
KRunner (KDE Plasma 6): type `wk` and a word, and its entries appear.

    wk rosa            the entries of "rosa", in the languages of py-wk
    wk rosa @la        only Latin (codes or names: @la,es  @Spanish)
    wk ice cream @en   expressions of several words

Each match is the entry of one part of speech of one language: the word,
the language and the part of speech, then the headword line (`rosa f
(genitive rosae); first declension`) and the first definitions.  A word
without a page gives the pages whose titles begin like it ("did you
mean").

Enter opens the entry in the window of py-wk, in its language; the
actions copy the entry (with all its definitions), open it on Wiktionary,
and open the settings of the runner.  The entries follow the settings of
py-wk (the languages, the preferred languages first), as its window and
command line do.

Wiktionary is on the network, so the runner waits for a short pause in
the typing before it asks (the queries replaced by the next keystroke are
never sent), and asks on a thread, so KRunner is never kept waiting.  The
pages stay in py-wk's disk cache, and the last results in memory: a word
looked up a moment ago is shown at once.

Settings
--------

In KRunner, `wk ?` (or `wk settings`) gives a single match, "py-wk
settings", that opens a small window with the settings of the runner
itself.  So do "py-wk in KRunner" in the application menu, the Settings
action of each match, and `python3 settings_dialog.py`:

- the prefix that starts a search (`wk` by default): a word, without spaces;
- the languages shown: as in py-wk, or others for KRunner only (codes
  or names, separated by commas, or `all`); `@` in a query overrides them;
- how many results to show, at most (12 by default);
- how many definitions each match shows (3 by default; Copy takes them all).

They are kept in `~/.config/krunner-py-wk/settings.ini`, and seen at the
next search.

Installing
----------

On Fedora, the easiest is the package from
[Copr](https://copr.fedorainfracloud.org/coprs/nivaca/krunner-py-wk/),
which brings py-wk (its package, from nivaca/py-wk) and the rest with
it, and which `dnf upgrade` keeps up to date:

    $ sudo dnf copr enable nivaca/krunner-py-wk
    $ sudo dnf install krunner-py-wk
    $ kquitapp6 krunner          # (it starts again when called)

It is built for Fedora 45 and later, as py-wk's package.  It installs the
runner for every user, in `/usr/share/krunner-py-wk`, with the same three
files as `install.py` below, in `/usr/share`; it uses py-wk in
`/usr/share/py-wk`.  If you used `install.py` before, run `python3
uninstall.py` first, so that your own files do not hide the package's.
`packaging/build-rpm.sh` builds it from this folder, and
`packaging/COPR.org` tells how it is published; the version is that of
`packaging/krunner-py-wk.spec`.

Since 1.2, a release has these files:

    krunner-py-wk-VERSION-1.fc45.noarch.rpm   the package for Fedora, signed
    krunner-py-wk-VERSION.zip                 the source, for install.py
    FILE.asc                                  the signature of each file
    SHA256SUMS, SHA256SUMS.asc                the checksums, and their signature
    RPM-GPG-KEY-krunner-py-wk                 the key that signs them all

Every file, and the tag of the version, is signed with the author's key,
fingerprint `8187 0643 CA22 1AF9 0C30 554E BE68 32CD 3599 4948` (a copy
of the public key is in `packaging/RPM-GPG-KEY-krunner-py-wk`).
`tools/release.py` checks each signature with the published key before it
publishes anything.  To check a download, import the key once, then check
the file's signature and its checksum:

    $ gpg --import RPM-GPG-KEY-krunner-py-wk
    $ gpg --verify krunner-py-wk-VERSION-1.fc45.noarch.rpm.asc krunner-py-wk-VERSION-1.fc45.noarch.rpm
    $ gpg --verify SHA256SUMS.asc SHA256SUMS && sha256sum -c --ignore-missing SHA256SUMS

The RPM carries its signature inside too: after `sudo rpm --import
RPM-GPG-KEY-krunner-py-wk`, `rpm -K` checks it.  The tag can be checked in
a clone with `git tag -v vVERSION`.  Every release since 1.2 is also kept
on Zenodo, with the source and the same signed files:
[10.5281/zenodo.24988124](https://doi.org/10.5281/zenodo.24988124) (this
DOI always leads to the newest version).

To run it from a clone instead, it needs Python 3.14 or later, py-wk (by
default in the folder `py-wk`, or `py-wtk` or `py-wkt`, its earlier names,
next to this one), and the D-Bus bindings of Python, which Fedora KDE
usually has already:

    $ sudo dnf install python3-dbus python3-gobject

Then:

    $ python3 install.py [--py-wk FOLDER]

This writes three files, and restarts KRunner:

- `~/.local/share/krunner/dbusplugins/py-wk.desktop`: tells KRunner
  about the runner.  KRunner sends it every query; the runner answers only
  those that start with the prefix.
- `~/.local/share/dbus-1/services/io.github.nivaca.PyWkKRunner.service`:
  lets D-Bus start `krunner_py_wk.py` the first time KRunner needs it.
  It stays running, so each query is quick.
- `~/.local/share/applications/krunner-py-wk-settings.desktop`: the
  settings, in the application menu.

If py-wk's `py-wk-install.py` installed its icon, the matches show it.

`python3 uninstall.py` (or `python3 install.py --uninstall`) removes
them, stops the runner and restarts KRunner; this folder and py-wk are
left as they are.  After changing the program or moving py-wk, run
`install.py` again (it also stops the running runner).  The runner can be
turned off in System Settings > Search > KRunner.

Coming from krunner-py-wtk (1.0.1 or earlier): run `python3 install.py` in
this folder.  It removes the three files that krunner-py-wtk wrote, stops
that runner, and writes its own.  The settings in
`~/.config/krunner-py-wtk/settings.ini` move to `~/.config/krunner-py-wk/`
the first time the runner reads them; a prefix you had chosen is kept, but
if it was the default one, `wtk` (left as it was, or saved in the file),
type `wk` now, or set the prefix again.

How it works
------------

- `krunner_py_wk.py`: the D-Bus runner (the interface
  `org.kde.krunner1`: Actions, Match, Run).  Match answers asynchronously:
  at once when the results are at hand, else after the pause, from a
  thread.
- `lookup.py`: the matches for a query, from py-wk (its client of
  Wiktionary, its rendering of entries in brief); it knows nothing of
  D-Bus.
- `settings_dialog.py`: the settings window; `runner_settings.py`: the
  file that keeps them.
- `install.py`: the three files above; `uninstall.py` removes them.
- `tests/`: `python3 tools/test.py` runs them all at once, each file in a
  process of its own (no network needed: they use a made-up page).
- `packaging/`: the RPM (`build-rpm.sh`, the spec); `tools/release.py`
  makes a release (Copr first, then the signed tag and GitHub, then
  Zenodo), with `tools/sign_release.py` and `tools/zenodo.py`.

To see what it does, stop it (`python3 -c 'import install;
install.stop_runner()'`) and start it by hand, `python3
krunner_py_wk.py`: its errors are written to the terminal.

Licence
-------

GNU General Public License, version 3 or later (see LICENSE), as py-wk.  ©
2026 Nicolas Vaughan <nicolasvaughan@proton.me>.  The content of the entries
comes from Wiktionary and its authors, under the licence CC BY-SA 4.0.  The
free software and content it uses, with their authors and licences, are
listed in [docs/THIRD-PARTY.md](docs/THIRD-PARTY.md).
