How krunner-py-wk was made
==========================

krunner-py-wk puts py-wk, my reader of the English Wiktionary, in
KRunner, the launcher of KDE Plasma 6: one types `wk` and a word, and
its entries appear, one for each part of speech of each language, with
the headword line and the first definitions.  Nicolas Vaughan made it in
November 2026; until the version 1.0.1 it was called krunner-py-wtk, as
py-wk was called py-wtk.  It came after krunner-py-words, which does the
same for my Latin dictionary, and it follows its design; but Wiktionary is
on the network, and that changed most of it.  Here I explain how it was
made, in six stages.

krunner-py-wk is free software, under the GNU General Public License,
version 3 or later, as py-wk.  It is written in Python, which is under the
Python Software Foundation License, and it uses dbus-python (MIT licence)
and PyGObject (LGPL 2.1 or later) to speak with D-Bus, and Tkinter (part
of Python) for its settings window.  The entries come from Wiktionary and
its authors, under the licence CC BY-SA 4.0, through py-wk; the runner
only shows them.  No code was copied from other projects.
[THIRD-PARTY.md](THIRD-PARTY.md) lists what it uses, with the authors and
licences.

Nicolas Vaughan is Associate Professor of Literature at the School of Arts
and Humanities of the Universidad de los Andes, Bogotá, Colombia.

1. A first version
------------------

The first version is of 5 November 2026.  Like krunner-py-words,
it is a program that D-Bus starts the first time KRunner needs it, and
that answers KRunner's interface `org.kde.krunner1`; it imports py-wk from
its folder and uses its client of Wiktionary, its disk cache of pages and
its settings, so that the runner, the window and the command line agree.

The difficulty was the network.  KRunner calls Match at every keystroke,
and a page of Wiktionary can take a second or more to arrive; asking for
every partial word would send a dozen requests for one word, and keep
KRunner waiting.  So Match answers asynchronously.  If the query was
answered a moment ago, its results are kept in memory and go back at
once.  If not, the runner waits for a short pause in the typing (350
milliseconds); a query that the next keystroke has replaced is never
sent, and only the last one is looked up, on a thread of its own.  A
network error is shown as a note and not remembered, so the next query
tries again.

Each match is one part of speech of one language.  The runner asks py-wk
for its brief rendering of the entry and cuts it into parts: the headword
line (`rosa f (genitive rosae); first declension`) and the definitions,
with the sub-senses folded into the sense they belong to, as in
"inflection of x:".  The first definitions are shown, and Copy takes them
all.  `@la` or `@Spanish` in the query limits the languages, and a word
without a page gives the pages whose titles begin like it ("did you
mean").  A small Tkinter window holds the runner's own settings: the
prefix, the languages, the number of results and of definitions; it takes
py-wk's dark mode and fonts.

2. The first release
--------------------

On 17 November the runner began to require Python 3.14 or later, and to
say so when started with an older one.  That version, 1.0.1, was the
first published: a ZIP with the whole program, to install with
`python3 install.py`, which writes the plugin for KRunner, the D-Bus
service and the entry of the settings in the menu.

3. A new name
-------------

When py-wtk became py-wk, the runner followed, in the version 1.1 (21
November): its program, its D-Bus service, its plugin, its settings and
its prefix (`wtk` became `wk`).  A rename leaves things behind on the
machines where the old version was installed, so `install.py` removes the
three files of krunner-py-wtk, but only if they name its service, program
or folder, and stops the old runner; the old settings move once to the
new folder.  The runner also finds py-wk in a folder with any of its
earlier names.

4. GitHub alone, and the licences
---------------------------------

In December the documentation stopped naming Codeberg, since my projects
are now published on GitHub alone.  On 8 December the licence moved to
`LICENSE`, and the free software and the content the runner uses got a
list of their own, with their authors and licences.

5. A package for Fedora
-----------------------

The same day, with the version 1.2, the runner got what krunner-py-words
had had since November: an RPM, built on Copr (`nivaca/krunner-py-wk`)
with py-wk's own package as a dependency, so that enabling the one
project enables the other.  The package installs for every user the
three files that `install.py` writes for one, and the D-Bus service names
py-wk's folder in `/usr/share`.  Since py-wk's package needs Python 3.15,
the runner's is built only for Fedora 45 and later.

The spec's `%check` runs the runner's tests with the installed py-wk.
They look for py-wk next to the runner's folder, so the check puts a
link there for the time of the tests; the page they use is made for
them, which matters here, because Copr builds without network.  The
release tools came from krunner-py-words as they were: every file signed
and checked with only the published key, Copr first, then the signed tag
and GitHub, then Zenodo.  A new test checks that the version of the
runner is the spec's, which the release reads.

6. A security audit
-------------------

At the end of 2026 I audited the runner together with py-wk, which it
uses for everything that comes from Wiktionary.  The runner itself held
well: KRunner gets every text through `html.escape`, the address it
opens is always that of the entry on Wiktionary, and `Run` only takes
the matches of the last answer.  One thing was wrong, though it was a bug
more than a danger: Enter passed the word to `py-wk-gui` first and its
options after it, so a word that begins with a hyphen, as the suffixes of
Wiktionary do (*-ism*, *-ing*), was read as an option, and the window
did not open.  Now `window_command` puts the options first and the word
after `--`.  The control characters a page could bring are dropped by
py-wk itself, when it parses the page, so the runner gets its text
clean as well.

Testing
-------

The program has 52 tests in `tests/`.  Of the runner's own, 22, they check the reading of a query
(the word and the `@` languages), the shortening of long definitions, the
entries cut from a rendered page (parts of speech, headword lines,
sub-senses, languages), the suggestions for a missing word, the memory of
recent queries and that network errors are not remembered, the matches
the runner gives (and that only the last query of a burst of typing is
looked up), the settings file, with its wrong values, and that the
version is the spec's, and that a word beginning with a hyphen reaches
`py-wk-gui` as a word, not as an option.  They need no network: they use a page made for
them.  The other 30 check the release tools: the signatures (every file
signed and checked, another key refused, missing files named), what stays
in `dist/` (and that no old package is left in `build/`), and the deposit for Zenodo, with a fake Zenodo and a key made
for the tests.  `tools/test.py` runs them all at the same time, each file
in a process of its own, in about six seconds.

Other things were checked by hand: the runner was asked by D-Bus, as
KRunner asks, and used in KRunner itself, and the RPM was built here and
its contents looked at.  The program has 33 files, around 5,600 lines;
3,700 of them are Python, 975 in the runner itself and the rest in the
tests and the release tools.
