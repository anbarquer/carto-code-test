# -*- coding: utf-8 -*-

from typing import Dict, Union, List

from requests import Session, Response

from carto_code_test.port.v1.queries import QUERIES

# Declare stations expected return data
StatsRow = Dict[str, Union[str, float]]


class StationPort(object):
    def __init__(self) -> None:
        self._session = Session()

    def _get_data(self, url: str) -> Dict:
        response_data: Response = self._session.get(url=url)

        if response_data.status_code != 200:
            raise

        return response_data.json()

    def get_station_data(self, query: str, data: Dict[str, str]) -> List[StatsRow]:
        """
        """
        url: str = QUERIES.get(query).format(**data)
        response_data: Dict = self._get_data(url=url)

        return response_data.get('rows')
