# -*- coding: utf-8 -*-

from carto_code_test.port.v1.station import StationPort


class Adapter(object):
    """ Base class for all adapters in the v1 API """

    def __init__(self):
        """ Instantiate the data layer interfaces"""
        self._station_interface: StationPort = StationPort()
