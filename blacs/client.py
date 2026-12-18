#####################################################################
#                                                                   #
# /blacs/client.py                                                  #
#                                                                   #
# Copyright 2026, JQI                                               #
# Author: Ian Spielman                                              #
#                                                                   #
# This file is part of blacs, in the labscript suite                #
# (see http://labscriptsuite.org), and is licensed under the        #
# Simplified BSD License. See the license.txt file in the root of   #
# the project for the full license.                                 #
#                                                                   #
#####################################################################
"""The client through which other programs reach BLACS's server."""

from labscript_utils.ls_zprocess import ZMQClient

DEFAULT_PORT = 42517


class BlacsClient(ZMQClient):
    """A client of a BLACS server."""

    server = 'blacs'
    default_port = DEFAULT_PORT

    def get_status(self):
        """Return what BLACS is doing.

        Returns
        -------
        dict
            ``requesting_shots``, whether BLACS is asking runmanager for shots;
            ``status``, the text of its status display; ``shot_id`` and
            ``shot_path`` of the shot it is running, the path
            shared-drive-agnostic, ``shot_id`` None for a local override shot
            and both None when no shot is running; and ``error``, why BLACS
            stopped requesting shots, or None. ``local_override_configured``
            indicates whether the Local override field is filled in.
        """
        return self.request('get_status')

    def set_requesting_shots(self, enabled: bool):
        """Set the Request shots button. Enabling can run the configured local
        override. Disabling stops future requests and lets shots already taken finish."""
        self.request('set_requesting_shots', enabled)

    def list_tabs(self) -> list[dict[str, str]]:
        """Return the exact names and kinds of the BLACS tabs."""
        return self.request('list_tabs')

    def get_tab_status(self, tab_name: str) -> dict[str, object]:
        """Return the device state, readiness, and latest restart attempt."""
        return self.request('get_tab_status', tab_name)

    def get_tab_error(self, tab_name: str) -> dict[str, object]:
        """Return the current error display and the device's traceback records."""
        return self.request('get_tab_error', tab_name)

    def restart_tab(self, tab_name: str) -> dict[str, object]:
        """Start a device restart and return its ID and initial status."""
        return self.request('restart_tab', tab_name)
