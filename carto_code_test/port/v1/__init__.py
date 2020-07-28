# -*- coding: utf-8 -*-

from abc import ABC, abstractmethod
from functools import lru_cache
from typing import Dict

from requests import Session, Response


class CARTORequestException(Exception):
    """ This exception is raised if any CARTO API request returns an error response """
    pass


class Port(ABC):
    """ This class is a wrapper for all the required actions the CARTO API """

    @abstractmethod
    def __init__(self):
        self._session = Session()

    @lru_cache
    def _get_data(self, url: str) -> Dict:
        """
            Make a GET request to the given url. If the response status code != 200 then
            it raises an exception.
            CARTO API reference: https://carto.com/developers/sql-api/reference
        """
        response: Response = self._session.get(url=url)

        if response.status_code == 400:
            raise CARTORequestException(''.join(response.json().get('error')))

        return response.json()
