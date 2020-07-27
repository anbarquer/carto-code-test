# -*- coding: utf-8 -*-

from typing import Dict

from carto_code_test.adapter.v1 import Adapter
from carto_code_test.port.v1.exception import CARTORequestException


class StationAdapter(Adapter):
    """

    """

    def __init__(self):
        super().__init__()

    def get_station_data(self, query: str, request_data: Dict[str, str]):
        try:
            # Exception handling X
            # data validation -
            return self._station_interface.get_station_data(query=query, data=request_data)
        except CARTORequestException:
            return []
