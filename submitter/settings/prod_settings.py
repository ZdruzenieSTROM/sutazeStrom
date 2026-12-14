from .extra_settings import load_extra_settings
from submitter.settings.test_settings import *  # pylint: disable=wildcard-import,unused-wildcard-import

DEBUG = True

INSTALLED_APPS = [*INSTALLED_APPS, "dockerflow.django"]

globals().update(load_extra_settings())
