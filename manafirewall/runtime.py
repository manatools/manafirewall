'''
Python manafirewall.runtime contains runtime metadata 
helpers for the manafirewall About dialog.

License: GPL-3.0-or-later

Author:  Angelo Naselli <anaselli@linux.it>

@package manafirewall
'''

import gettext
from importlib import metadata

import manatools.aui.yui as MUI

_ = gettext.gettext


def python_manatools_version() -> str:
    """Return the installed python-manatools version or a source fallback."""
    try:
        return metadata.version("python-manatools")
    except metadata.PackageNotFoundError:
        return "source checkout"


def runtime_about_information() -> str:
    """Return python-manatools and AUI backend details as HTML."""
    return (
        "<h3>%s</h3>" % _("Runtime")
        + "<ul>"
        + "<li><b>python-manatools:</b> %s</li>" % python_manatools_version()
        + "<li><b>%s</b> %s</li>"
        % (_("User interface backend:"), MUI.YUI.backend_name())
        + "</ul>"
    )
