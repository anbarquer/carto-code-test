# -*- coding: utf-8 -*-

from typing import Dict, Union, List

from requests import Session, Response

from carto_code_test.port.v1.exception import CARTORequestException
from carto_code_test.port.v1.filters import add_filters
from carto_code_test.port.v1.queries import QUERIES

# Stations expected return data type
StatsRow = Dict[str, Union[str, float]]


class StationPort(object):
    """ This class is a wrapper for all the required actions regarding the stations data """

    def __init__(self) -> None:
        self._session = Session()

    def _get_data(self, url: str) -> Dict:
        """
            Make a GET request to the given url. If the response status code != 200 then
            it raises an exception.
            CARTO API reference: https://carto.com/developers/sql-api/reference
        """
        response_data: Response = self._session.get(url=url)

        if response_data.status_code != 200:
            raise CARTORequestException(f'{response_data.status_code}\tURL: {url}')

        return response_data.json()

    def get_station_data(self, query: str, data: Dict[str, str]) -> List[StatsRow]:
        """ Mount the needed URL to make a request and return the results """
        url: str = QUERIES.get(query).format(**data,
                                             filters=add_filters(request_data=data))
        response_data: Dict = self._get_data(url=url)

        return response_data.get('rows')
