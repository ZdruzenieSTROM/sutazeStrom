"""Load optional YAML overrides for the managed deployment."""

from os import environ
from pathlib import Path

import yaml
from django.core.exceptions import ImproperlyConfigured


def load_extra_settings():
    """Return Django settings to apply after the defaults."""
    config_path = environ.get("DJANGO_EXTRA_CONFIG_FILE")
    if config_path is None:
        return {}

    try:
        with Path(config_path).open(encoding="utf-8") as config_file:
            config = yaml.safe_load(config_file)
    except (OSError, UnicodeError, yaml.YAMLError) as error:
        raise ImproperlyConfigured(f"Cannot load Django settings from {config_path}.") from error

    if not isinstance(config, dict) or not all(
        isinstance(key, str) and key.isupper() for key in config
    ):
        raise ImproperlyConfigured(f"Expected a mapping of Django settings in {config_path}.")
    return config
