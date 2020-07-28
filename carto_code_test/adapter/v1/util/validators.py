# -*- coding: utf-8 -*-

from datetime import datetime
from typing import Dict

import ujson
from flask import request
from jsonschema import validate, FormatChecker

from carto_code_test.api.v1.schema.station import SCHEMA


class DateRangeException(Exception):
    """ This exception is raised if the start date is greater than the end date """
    pass


def validate_station_payload(req: request) -> Dict:
    """
        Validates input request data
        - request: Flask request
    """
    data = ujson.loads(req.data.decode('utf-8'))
    endpoint, method = request.base_url.rsplit('/', 1).pop(), request.method
    validate(instance=data, schema=SCHEMA.get(endpoint).get(method), format_checker=FormatChecker())

    if data.get('date_start') is not None and data.get('date_end') is not None:
        start = datetime.strptime(data.get('date_start'), '%Y-%m-%d')
        end = datetime.strptime(data.get('date_end'), '%Y-%m-%d')
        if start >= end:
            raise DateRangeException('date_start must be lower than date_end')

    # PostgreSQL in operator syntax declare the list between parentheses: "where value in ('a', 'b')"
    if data.get('stations') is not None:
        data.update({
            'stations': str(tuple(data.get('stations'))).replace(',)', ')')
        })

    return data
