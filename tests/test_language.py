import os
import tempfile
from unittest import TestCase, mock

from chwall import configure_language


class TestLanguage(TestCase):
    def write_config(self, content):
        temp = tempfile.NamedTemporaryFile(mode="w", delete=False)
        self.addCleanup(os.unlink, temp.name)
        with temp:
            temp.write(content)
        return temp.name

    def test_explicit_language(self):
        config = self.write_config("general:\n  language: en\n")
        with mock.patch.dict(os.environ, {"LANGUAGE": "ru"}):
            configure_language(config)
            self.assertEqual(os.environ["LANGUAGE"], "en")

    def test_system_language_preserves_environment(self):
        config = self.write_config("general:\n  language: system\n")
        with mock.patch.dict(os.environ, {"LANGUAGE": "ru"}):
            configure_language(config)
            self.assertEqual(os.environ["LANGUAGE"], "ru")

    def test_invalid_config_is_ignored(self):
        config = self.write_config("- invalid\n- config\n")
        with mock.patch.dict(os.environ, {"LANGUAGE": "ru"}):
            configure_language(config)
            self.assertEqual(os.environ["LANGUAGE"], "ru")
