# -*- coding: utf-8 -*-

from typing import Dict
from unittest import mock

import pytest
from jsonschema import ValidationError

from carto_code_test.adapter.v1.util.validators import validate_station_payload, DateRangeException
from carto_code_test.api.v1.schema.station import SCHEMA
from carto_code_test.app import app


def test_station_validator_ok():
    """ If the request body params are correct the validator returns the expected formatted data """
    params: Dict[str, str] = {
        'date_start': '2016-10-02',
        'date_end': '2016-10-05',
        'measure': 'max',
        'variable': 'no2'
    }
    with app.test_request_context() as mock_ctx:
        with mock.patch('carto_code_test.adapter.v1.util.validators.ujson') as mock_ujson:
            mock_ujson.loads.return_value = params
            with mock.patch('carto_code_test.adapter.v1.util.validators.validate') as mock_validate:
                mock_validate.return_value = None
                mock_ctx.request.base_url = '/this/api/v1/endpoint'

                with mock.patch.dict(SCHEMA, {
                    'endpoint': {
                        'GET': {}
                    }
                }):
                    assert validate_station_payload(req=mock_ctx.request) == params
                    assert mock_ujson.loads.call_count == 1
                    assert mock_validate.call_count == 1


def test_station_validator_jsonschema_error():
    """ If the request body params don't satisfy the jsonschema it raises an exception """

    with app.test_request_context() as mock_ctx:
        with mock.patch('carto_code_test.adapter.v1.util.validators.ujson') as mock_ujson:
            mock_ujson.loads.return_value = {'test': 'test'}
            mock_ctx.request.base_url = '/this/api/v1/endpoint'
            with mock.patch.dict(SCHEMA, {
                'endpoint': {
                    'GET': {}
                }
            }):
                with mock.patch('carto_code_test.adapter.v1.util.validators.validate') as mock_validate:
                    mock_validate.side_effect = ValidationError('error')
                    with pytest.raises(ValidationError) as mock_jsonschema_validation_exception:
                        validate_station_payload(req=mock_ctx.request)
                        assert mock_ujson.loads.call_count == 1
                        assert mock_jsonschema_validation_exception.value is not None


def test_station_validator_date_range_error():
    """ If the request body params date ranges are incorrect (start >= end) it raises an exception """

    with app.test_request_context() as mock_ctx:
        with mock.patch('carto_code_test.adapter.v1.util.validators.ujson') as mock_ujson:
            mock_ujson.loads.return_value = {
                'date_start': '2017-10-02',
                'date_end': '2016-10-05',
            }
            mock_ctx.request.base_url = '/this/api/v1/endpoint'
            with mock.patch.dict(SCHEMA, {
                'endpoint': {
                    'GET': {}
                }
            }):
                with mock.patch('carto_code_test.adapter.v1.util.validators.validate') as mock_validate:
                    mock_validate.return_value = None
                    with pytest.raises(DateRangeException) as mock_jsonschema_validation_exception:
                        validate_station_payload(req=mock_ctx.request)
                        assert mock_ujson.loads.call_count == 1
                        assert mock_jsonschema_validation_exception.value is not None


def test_station_validator_formatting():
    """ If the station filter param is used the validator formats the list in order to be postgresql compliant """

    with app.test_request_context() as mock_ctx:
        with mock.patch('carto_code_test.adapter.v1.util.validators.ujson') as mock_ujson:
            mock_ujson.loads.return_value = {
                'date_start': '2016-10-02',
                'date_end': '2016-10-05',
                'stations': ['aq_jaen']
            }
            mock_ctx.request.base_url = '/this/api/v1/endpoint'
            with mock.patch.dict(SCHEMA, {
                'endpoint': {
                    'GET': {}
                }
            }):
                with mock.patch('carto_code_test.adapter.v1.util.validators.validate') as mock_validate:
                    mock_validate.return_value = None
                    assert validate_station_payload(req=mock_ctx.request).get('stations') == '(\'aq_jaen\')'
                    assert mock_ujson.loads.call_count == 1
