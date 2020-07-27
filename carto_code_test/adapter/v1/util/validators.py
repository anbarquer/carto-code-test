# -*- coding: utf-8 -*-

from typing import Dict

import ujson
from flask import request
from jsonschema import validate, FormatChecker

from carto_code_test.api.v1.schema.station import SCHEMA


def validate_station_payload(req: request) -> Dict:
    """
        Validates input request data
        - request: Flask request
    """
    data = ujson.loads(req.data.decode('utf-8'))
    endpoint, method = request.base_url.rsplit('/', 1).pop(), request.method
    validate(instance=data, schema=SCHEMA.get(endpoint).get(method), format_checker=FormatChecker())

    return data
