# -*- coding: utf-8 -*-

from functools import lru_cache
from typing import Dict

from carto_code_test.adapter.v1 import Adapter


class StationAdapter(Adapter):
    """

    """

    def __init__(self):
        super().__init__()

    @lru_cache
    def get_statistical_measurements(self, request_data: Dict[str, str]):
        """

        :return:
        """
        return self._station_interface.get_station_data(query='stats', data=request_data)

    @lru_cache
    def get_spatial_measurements(self, request_data: Dict[str, str]):
        """

        :return:
        """
        return self._station_interface.get_station_data(query='spatial', data=request_data)

    @lru_cache
    def get_timeseries_measurements(self, request_data: Dict[str, str]):
        """

        :param request_data:
        :return:
        """
        return self._station_interface.get_station_data(query='series', data=request_data)


