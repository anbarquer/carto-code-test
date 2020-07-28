# -*- coding: utf-8 -*-

from typing import Dict, List
from unittest import mock

import pytest

from carto_code_test.port.v1.station import StationPort
from carto_code_test.port.v1.util.exception import CARTORequestException


def test_station_port_spatial_data_ok():
    """ The port can retrieve statistics data using a spatial join """

    port: StationPort = StationPort()
    params: Dict[str, str] = {
        'date_start': '2016-10-02',
        'date_end': '2016-10-05',
        'measure': 'max',
        'variable': 'no2'
    }

    with mock.patch.object(port, '_get_data') as mock_get_data:
        mock_get_data.return_value: Dict[str, List] = {
            'rows': []
        }
        assert port.get_spatial_data(data=params) == []
        assert mock_get_data.call_count == 1


def test_station_port_timeserie_data_ok():
    """ The port can retrieve timeserie data for stations """

    port: StationPort = StationPort()
    params: Dict[str, str] = {
        'date_start': '2016-10-02',
        'date_end': '2016-11-05',
        'measure': 'avg',
        'variable': 'co',
        'interval': 'day'
    }

    with mock.patch.object(port, '_get_data') as mock_get_data:
        mock_get_data.return_value: Dict[str, List] = {
            'rows': []
        }
        assert port.get_timeserie_data(data=params) == []
        assert mock_get_data.call_count == 1


def test_station_port_request_error():
    """ The port instance must throw an exception if the request returns a non 200 status code """

    port: StationPort = StationPort()
    params: Dict[str, str] = {
        'date_start': '2016-10-02',
        'date_end': '2016-12-02',
        'measure': 'min',
        'variable': 'pm10'
    }

    with pytest.raises(CARTORequestException) as mock_carto_exception:
        with mock.patch.object(port._session, 'get') as mock_session_get:
            mock_session_get.side_effect = CARTORequestException
            port.get_spatial_data(data=params)
            assert mock_session_get.call_count == 1
            assert mock_carto_exception.value is not None
