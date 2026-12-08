"""Wallpaper changer daemon and client"""

import os

__version__ = "0.7.3"
__author__ = "Étienne Pflieger"
__email__ = "etienne@pflieger.bzh"


SUPPORTED_LANGUAGES = {"en", "ru"}


def configure_language(config_file=None):
    """Apply configured interface language before translated modules load."""
    try:
        import yaml
    except ImportError:
        return
    if config_file is None:
        config_home = os.environ.get(
            "XDG_CONFIG_HOME", os.path.expanduser("~/.config")
        )
        config_file = os.path.join(config_home, "chwall.yml")
    try:
        with open(config_file, "r") as stream:
            config = yaml.safe_load(stream) or {}
    except (OSError, yaml.YAMLError):
        return
    if not isinstance(config, dict):
        return
    general = config.get("general", {})
    if not isinstance(general, dict):
        return
    language = general.get("language", "system")
    if language in SUPPORTED_LANGUAGES:
        os.environ["LANGUAGE"] = language


configure_language()
