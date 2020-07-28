# -*- coding: utf-8 -*-

from unittest import mock

from jsonschema import ValidationError

from carto_code_test.adapter.v1.station import StationAdapter, DateRangeException
from carto_code_test.app import app
from carto_code_test.port.v1 import CARTORequestException


def test_station_adapter_carto_error():
    """ If api wrapper raises an exception the class catches it and return the message """

    with app.test_request_context() as mock_ctx:
        adapter: StationAdapter = StationAdapter()
        with mock.patch.object(adapter, '_station_interface') as mock_station_interface:
            with mock.patch('carto_code_test.adapter.v1.station.validate_station_payload'):
                mock_station_interface.get_spatial_data = mock.MagicMock()
                mock_station_interface.get_spatial_data.side_effect = CARTORequestException('carto api error')
                _, message = adapter.get_spatial_data(req=mock_ctx.request)
                assert mock_station_interface.get_spatial_data.call_count == 1
                assert message == {'error': 'carto api error'}


def test_station_validator_jsonschema_error():
    """ If jsonschema validation raises an exception the class catches it and return the message """

    with app.test_request_context() as mock_ctx:
        adapter: StationAdapter = StationAdapter()
        with mock.patch.object(adapter, '_station_interface') as mock_station_interface:
            with mock.patch('carto_code_test.adapter.v1.station.validate_station_payload') as mock_validate_payload:
                mock_validate_payload.side_effect = ValidationError('jsonschema error')
                mock_station_interface.get_spatial_data = mock.MagicMock()
                _, message = adapter.get_spatial_data(req=mock_ctx.request)
                assert mock_station_interface.get_spatial_data.call_count == 0
                assert message == {'error': 'jsonschema error'}


def test_station_date_range_error():
    """ If date range validation raises an exception the class catches it and return the message """

    with app.test_request_context() as mock_ctx:
        adapter: StationAdapter = StationAdapter()
        with mock.patch.object(adapter, '_station_interface') as mock_station_interface:
            with mock.patch('carto_code_test.adapter.v1.station.validate_station_payload') as mock_validate_payload:
                mock_validate_payload.side_effect = DateRangeException('date range error')
                mock_station_interface.get_timeserie_data = mock.MagicMock()
                _, message = adapter.get_timeserie_data(req=mock_ctx.request)
                assert mock_station_interface.get_spatial_data.call_count == 0
                assert message == {'error': 'date range error'}
