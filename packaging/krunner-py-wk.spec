# krunner-py-wk: py-wk, the reader of the English Wiktionary, in KRunner.
# Copyright (C) 2026 Nicolas Vaughan <nicolasvaughan@proton.me>
#
# This program is free software: you can redistribute it and/or modify it
# under the terms of the GNU General Public License as published by the
# Free Software Foundation, either version 3 of the License, or (at your
# option) any later version. This program is distributed WITHOUT ANY
# WARRANTY; see the LICENSE file, or <https://www.gnu.org/licenses/>.
#
# Build with packaging/build-rpm.sh, which makes the source tarball. The
# version of the program is this spec's Version (tools/release.py reads it).

%global py_wk_dir %{_datadir}/py-wk

Name:           krunner-py-wk
Version:        1.3.1
Release:        1%{?dist}
Summary:        py-wk, the reader of the English Wiktionary, in KRunner

License:        GPL-3.0-or-later
URL:            https://github.com/nivaca/krunner-py-wk
Source0:        %{name}-%{version}.tar.gz

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  desktop-file-utils
# For %check, which runs the tests with the py-wk package (from the Copr
# project nivaca/py-wk) and the runner's D-Bus modules.
BuildRequires:  py-wk
BuildRequires:  python3-dbus
BuildRequires:  python3-gobject-base

Requires:       python3 >= 3.14
Requires:       py-wk
Requires:       python3-dbus
Requires:       python3-gobject-base
# The settings window is Tk.
Requires:       python3-tkinter

%description
A runner for KRunner (KDE Plasma 6) that looks words up in the English
Wiktionary, through py-wk, as you type: "wk rosa" gives one match for each
part of speech of each language, with its headword line and its first
definitions, and "wk rosa @la" keeps only Latin. Enter opens the entry in
the window of py-wk; the actions copy the definitions, open the page
online, and open the settings of the runner.

%prep
%autosetup -n %{name}-%{version}

%build
# Nothing to build: the program is Python.

%install
# The runner's modules (not install.py and uninstall.py, which write the
# same files as this package, for the user, from a checkout).
install -d %{buildroot}%{_datadir}/%{name}
for f in lookup.py krunner_py_wk.py runner_settings.py settings_dialog.py; do
    install -pm 0644 "$f" %{buildroot}%{_datadir}/%{name}/
done
%py_byte_compile %{python3} %{buildroot}%{_datadir}/%{name}

subst() {
    sed -e 's|@VERSION@|%{version}|' -e 's|@PYTHON@|%{python3}|' \
        -e 's|@DATADIR@|%{_datadir}/%{name}|' \
        -e 's|@PY_WK@|%{py_wk_dir}|' "$1"
}
install -d %{buildroot}%{_datadir}/krunner/dbusplugins \
    %{buildroot}%{_datadir}/dbus-1/services
subst packaging/py-wk.desktop.in \
    > %{buildroot}%{_datadir}/krunner/dbusplugins/py-wk.desktop
subst packaging/io.github.nivaca.PyWkKRunner.service.in \
    > %{buildroot}%{_datadir}/dbus-1/services/io.github.nivaca.PyWkKRunner.service
subst packaging/krunner-py-wk-settings.desktop.in \
    > krunner-py-wk-settings.desktop
desktop-file-install --dir=%{buildroot}%{_datadir}/applications \
    krunner-py-wk-settings.desktop

%check
desktop-file-validate \
    %{buildroot}%{_datadir}/applications/krunner-py-wk-settings.desktop
! grep -rl '@[A-Z_]*@' %{buildroot}%{_datadir}/krunner \
    %{buildroot}%{_datadir}/dbus-1 %{buildroot}%{_datadir}/applications
# No settings or cache of the builder's, and no network: the tests use a
# page made for them.
export HOME="$PWD/check-home" XDG_CONFIG_HOME="$PWD/check-home/config" \
    XDG_CACHE_HOME="$PWD/check-home/cache"
# The tests find py-wk next to this folder: the installed one.
ln -sfn %{py_wk_dir} ../py-wk
# The tests of the program, in parallel (each file in a process of its
# own; the release tools' tests need git, and stay out).
%{python3} tools/test.py test_lookup test_runner test_settings
rm -f ../py-wk
# The installed runner loads (with D-Bus) and with the installed py-wk.
cd %{buildroot}%{_datadir}/%{name}
%{python3} -c '
import lookup, krunner_py_wk
lookup.use("%{py_wk_dir}")
assert krunner_py_wk.strip_prefix("wk rosa @la") == "rosa @la"
'
cd -

%files
%license LICENSE
%doc README.md
%{_datadir}/%{name}/
%{_datadir}/krunner/dbusplugins/py-wk.desktop
%{_datadir}/dbus-1/services/io.github.nivaca.PyWkKRunner.service
%{_datadir}/applications/krunner-py-wk-settings.desktop

%changelog
* Fri Jan 01 2027 Nicolas Vaughan <nicolasvaughan@proton.me> - 1.3.1-1
- Documentation revised in English and Spanish

* Tue Dec 29 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 1.3-1
- A word that begins with a hyphen (a suffix such as -ism) opens py-wk's window

* Tue Dec 08 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 1.2-1
- First package: the runner, started by D-Bus, for every user, with the
  py-wk package; its settings in the application menu
