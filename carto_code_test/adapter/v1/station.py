# -*- coding: utf-8 -*-

from typing import Dict, Tuple, Union, List

from flask import request
from jsonschema import ValidationError

from carto_code_test.adapter.v1 import Adapter
from carto_code_test.adapter.v1.util.validators import validate_station_payload
from carto_code_test.port.v1.util.exception import CARTORequestException

# Data types for the adapter. The DataRow can be either a string or a dictionary the DataResult is
# tuple with a boolean that tells the operation result and the data
StationDataRow = Union[Dict[str, str], List[Dict[str, Union[str, float]]]]
StationDataResult = Tuple[bool, StationDataRow]


class StationAdapter(Adapter):
    """ This class is in charge of validating input data and handling exceptions """

    def __init__(self):
        super().__init__()

    def get_station_data(self, query: str, req: request) -> StationDataResult:
        """
            Validates body payload and retrieves data from CARTO API
             - query: stations data related query. defined in /port/v1/util/queries
             - req: Flask request
        """
        try:
            data: Dict = validate_station_payload(req=req)
            return True, self._station_interface.get_station_data(query=query, data=data)
        except (CARTORequestException, ValueError, ValidationError) as err:
            return False, {
                'error': err.args[0]
            }
