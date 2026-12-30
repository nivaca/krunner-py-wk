"""Pruebas de tools/release.py --keep-in-dist: dist/ guarda el ZIP del
código más reciente, en lugar de los viejos, junto al RPM; el código fuente
del depósito (.tar.gz) ya no se guarda allí."""

import importlib.util
import os
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_release():
    spec = importlib.util.spec_from_file_location(
        "release", os.path.join(ROOT, "tools", "release.py"))
    release = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(release)
    return release


class KeepInDistTests(unittest.TestCase):

    def test_newest_zip_replaces_older(self):
        """dist/ keeps the newest ZIP; the RPM there stays, and an old source
        tarball is deleted."""
        release = load_release()
        with tempfile.TemporaryDirectory() as tmp:
            for made, _ in release.kept():
                os.makedirs(os.path.join(tmp, os.path.dirname(made)), exist_ok=True)
                with open(os.path.join(tmp, made), "w") as f:
                    f.write("new")
            dist = os.path.join(tmp, "dist")
            os.mkdir(dist)
            for name in ("krunner-py-wk-0.0.1-source.tar.gz",
                         "krunner-py-wk-0.0.1.zip",
                         "krunner-py-wk-0.0.1-1.fc45.noarch.rpm"):
                with open(os.path.join(dist, name), "w") as f:
                    f.write("old")
            self.assertEqual(release.keep_in_dist(tmp), 0)
            self.assertEqual(sorted(os.listdir(dist)), sorted([
                "krunner-py-wk-0.0.1-1.fc45.noarch.rpm",
                f"krunner-py-wk-{release.VERSION}.zip"]))

    def test_old_packages_left_in_build_are_deleted(self):
        """ZIPs and tarballs that older releases left at the top of build/
        are deleted; build/rpm/ and build/release/ stay."""
        release = load_release()
        with tempfile.TemporaryDirectory() as tmp:
            for made, _ in release.kept():
                os.makedirs(os.path.join(tmp, os.path.dirname(made)), exist_ok=True)
                with open(os.path.join(tmp, made), "w") as f:
                    f.write("new")
            build = os.path.join(tmp, "build")
            os.makedirs(os.path.join(build, "rpm"))
            for name in ("krunner-py-wk-1.1.zip", "krunner-py-wtk-1.0.1.zip",
                         "krunner-py-wk-1.0-source.tar.gz"):
                with open(os.path.join(build, name), "w") as f:
                    f.write("old")
            self.assertEqual(release.keep_in_dist(tmp), 0)
            self.assertEqual(sorted(os.listdir(build)), ["release", "rpm"])

    def test_zip_is_published(self):
        """The ZIP of the source is made in build/release/ and published."""
        release = load_release()
        self.assertEqual(release.zip_file(), os.path.join(
            "build", "release", f"krunner-py-wk-{release.VERSION}.zip"))
        self.assertEqual([made for made, _ in release.kept()], [release.zip_file()])

    def test_missing_zip(self):
        """Without the ZIP it fails."""
        release = load_release()
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(release.keep_in_dist(tmp), 1)


if __name__ == "__main__":
    unittest.main()
