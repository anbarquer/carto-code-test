# -*- coding: utf-8 -*-

from typing import Dict, Tuple, Union, List, Callable

from flask import request
from jsonschema import ValidationError

from carto_code_test.adapter.v1 import Adapter
from carto_code_test.adapter.v1.util.validators import validate_station_payload, DateRangeException
from carto_code_test.port.v1.util.exception import CARTORequestException

# Data types for the adapter. The DataRow can be either a string or a dictionary the DataResult is
# tuple with a boolean that tells the operation result and the data
StationDataRow = Union[Dict[str, str], List[Dict[str, Union[str, float]]]]
StationDataResult = Tuple[bool, StationDataRow]


class StationAdapter(Adapter):
    """ This class is in charge of validating input data and handling exceptions """

    def __init__(self):
        super().__init__()

    @staticmethod
    def _validate_req(req: request, action: Callable) -> StationDataResult:
        """
            Validates body payload and retrieves data from CARTO API
             - query: stations data related query. defined in /port/v1/util/queries
             - action: the method that will receive the request data
        """
        try:
            data: Dict = validate_station_payload(req=req)
            return True, action(data=data)
        except (CARTORequestException, ValueError, ValidationError, DateRangeException) as err:
            # Known exception handling
            return False, {
                'error': err.args[0]
            }

    def get_spatial_data(self, req: request) -> StationDataResult:
        return StationAdapter._validate_req(req=req, action=self._station_interface.get_spatial_data)

    def get_timeserie_data(self, req: request) -> StationDataResult:
        return StationAdapter._validate_req(req=req, action=self._station_interface.get_timeserie_data)
