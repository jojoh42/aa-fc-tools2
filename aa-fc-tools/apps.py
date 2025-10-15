"""App Configuration"""

# Django
from django.apps import AppConfig

# AA Example App
from aafctools import __version__


class ExampleConfig(AppConfig):
    """App Config"""

    name = "aa-fc-tools"
    label = "aa-fc-tools"
    verbose_name = f"aa-fc-tools App v{__version__}"
