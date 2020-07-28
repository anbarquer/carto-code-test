# -*- coding: utf-8 -*-

from typing import Dict, Union, List

from carto_code_test.port.v1 import Port
from carto_code_test.port.v1.util.filters import add_station_filters, STATION_FILTERS
from carto_code_test.port.v1.util.queries import QUERIES

# Stations expected return data type
StatsRow = Dict[str, Union[str, float]]


class StationPort(Port):
    """ This class is a wrapper for all the required actions regarding the stations data """

    def __init__(self):
        super().__init__()

    def get_spatial_data(self, data: Dict[str, str]) -> List[StatsRow]:
        """ Build the SQL query and return the spatial station related data """
        url: str = QUERIES.get('spatial').format(**data,
                                                 filters=add_station_filters(request_data=data,
                                                                             filters=STATION_FILTERS))
        response_data: Dict = self._get_data(url=url)
        return response_data.get('rows')

    def get_timeserie_data(self, data: Dict[str, str]) -> List[StatsRow]:
        """ Build the SQL query and return the timeserie station related data """
        url: str = QUERIES.get('series').format(**data,
                                                filters=add_station_filters(request_data=data,
                                                                            filters=STATION_FILTERS))
        response_data: Dict = self._get_data(url=url)
        return response_data.get('rows')
