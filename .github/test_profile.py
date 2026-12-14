import subprocess
import unittest

from check_profile import directory, public_sources


class Profile(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.profile = subprocess.check_output(["git", "show", "HEAD:profile/README.md"], text=True)

    def test_reviewed_directory(self):
        targets = directory(self.profile)
        self.assertEqual(len(targets), 12)
        self.assertNotIn("backbar-dev/bookings", targets)
        self.assertEqual(directory(self.profile.replace("small web", "small community web")), targets)

    def test_navigation(self):
        for original, change in [
            ("backbar-dev/label", "backbar-dev/interlock"),
            ("uppertoe/vps-app-kit", "backbar-dev/circuit"),
            ("| Core |", "| Engineering |"),
            ("[Label]", "![Label]"),
            ("[Gas]", "`[Gas]"),
            ("[Monitor]", "[Extra](https://example.org) and [Monitor]"),
            ("# Backbar", "<!-- # Backbar"),
            ("Start with", "    Start with"),
            ("[Interlock]", "[Interlock](https://github.com/backbar-dev/interlock) and [Interlock]"),
            ("Bookings", "[Bookings](https://github.com/backbar-dev/bookings)"),
            ("unavailable for use", "ready to try"),
            ("Backbar provides", "Try the planner. Backbar provides"),
        ]:
            with self.subTest(change=change):
                self.assertIn(original, self.profile)
                with self.assertRaises(ValueError):
                    directory(self.profile.replace(original, change, 1))

    def test_public_observations(self):
        targets = directory(self.profile)
        rows = [[target, "public", False, "main"] for target in sorted(targets)]
        public_sources(targets, rows)
        name = rows[0][0]
        for change in [[], rows[:1] * 2, [[name, "private", False, "main"]],
                       [[name, "public", True, "main"]], [[name, "public", False, ""]]]:
            with self.subTest(change=change):
                with self.assertRaises(ValueError):
                    public_sources(targets, change + rows[1:])
