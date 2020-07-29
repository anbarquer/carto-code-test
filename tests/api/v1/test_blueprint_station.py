# -*- coding: utf-8 -*-

from typing import Dict
from unittest import mock

import ujson
from flask import Response


def test_station_empty_payload(mock_server):
    """ The body payload is empty """

    with mock.patch('carto_code_test.api.v1.blueprint.station.adapter') as mock_adapter:
        mock_adapter.get_timeserie_data = mock.MagicMock()
        mock_adapter.get_timeserie_data.return_value = False, {'error': 'error'}
        mock_adapter.get_spatial_data = mock.MagicMock()
        mock_adapter.get_spatial_data.return_value = False, {'error': 'error'}
        response_stats: Response = mock_server.post('/codetest/api/v1/station/statistics', data=ujson.dumps({}))
        response_ts: Response = mock_server.post('/codetest/api/v1/station/timeserie', data=ujson.dumps({}))

        assert response_ts.status == '400 BAD REQUEST'
        assert response_stats.status == '400 BAD REQUEST'


def test_station_wrong_statistics_payload(mock_server):
    """ The body payload doesn't have the expected format for the statistics /v1/station/statistics endpoint """

    wrong_statistics_payload: Dict[str, str] = {
        'date_start': '2016-10-02',
        'date_end': '2016-10-10',
        'measure': 'wrong',
        'variable': 'wrong'
    }
    with mock.patch('carto_code_test.api.v1.blueprint.station.adapter') as mock_adapter:
        mock_adapter.get_spatial_data = mock.MagicMock()
        mock_adapter.get_spatial_data.return_value = False, {'error': 'error'}
        response_stats: Response = mock_server.post('/codetest/api/v1/station/statistics',
                                                    data=ujson.dumps(wrong_statistics_payload))
        assert response_stats.status == '400 BAD REQUEST'


def test_station_wrong_timeserie_payload(mock_server):
    """ The body payload doesn't have the expected format for the statistics /v1/station/timeserie endpoint """

    wrong_timeserie_payload: Dict[str, str] = {
        'date_start': '2016-10-02',
        'date_end': '2016-10-10',
        'measure': 'min',
        'variable': 'pm10',
        'interval': 'wrong'
    }
    with mock.patch('carto_code_test.api.v1.blueprint.station.adapter') as mock_adapter:
        mock_adapter.get_timeserie_data = mock.MagicMock()
        mock_adapter.get_timeserie_data.return_value = False, {'error': 'error'}
        response_stats: Response = mock_server.post('/codetest/api/v1/station/timeserie',
                                                    data=ujson.dumps(wrong_timeserie_payload))
        assert response_stats.status == '400 BAD REQUEST'


def test_station_timeserie_ok(mock_server):
    """ The body payload has the expected format for the statistics /v1/station/timeserie endpoint """

    timeserie_payload: Dict[str, str] = {
        'date_start': '2016-10-02',
        'date_end': '2016-10-03',
        'measure': 'avg',
        'variable': 'co',
        'interval': 'day',
        'geom':
            ('{\'type\':\'Polygon\',\'coordinates\':[[[-3.63289587199688,40.56439731247202]'
             ',[-3.661734983325005,40.55618117044514],[-3.66310827434063,40.53583209794804],'
             '[-3.6378740519285206,40.52421992151271],[-3.6148714274168015,40.5239589506112],'
             '[-3.60543005168438,40.547181381686634],[-3.63289587199688,40.56439731247202]]]}')
    }
    with mock.patch('carto_code_test.api.v1.blueprint.station.adapter') as mock_adapter:
        mock_adapter.get_timeserie_data = mock.MagicMock()
        mock_adapter.get_timeserie_data.return_value = True, [
            {
                'avg': 0.544283850906738,
                'station_id': 'aq_jaen',
                'ts': 2
            },
            {
                'avg': 0.544363613209109,
                'station_id': 'aq_nevero',
                'ts': 2
            },
            {
                'avg': 0.552730696216678,
                'station_id': 'aq_salvia',
                'ts': 2
            }]
        response_stats: Response = mock_server.post('/codetest/api/v1/station/timeserie',
                                                    data=ujson.dumps(timeserie_payload))
        assert response_stats.status == '200 OK'


def test_station_statistics_ok(mock_server):
    """ The body payload has the expected format for the statistics /v1/station/statistics endpoint """

    timeserie_payload: Dict[str, str] = {
        'date_start': '2016-10-02',
        'date_end': '2016-10-03',
        'measure': 'min',
        'variable': 'co',
        'stations': ['aq_jaen', 'aq_salvia'],
        'geom':
            ('{\'type\':\'Polygon\',\'coordinates\':[[[-3.63289587199688,40.56439731247202]'
             ',[-3.661734983325005,40.55618117044514],[-3.66310827434063,40.53583209794804],'
             '[-3.6378740519285206,40.52421992151271],[-3.6148714274168015,40.5239589506112],'
             '[-3.60543005168438,40.547181381686634],[-3.63289587199688,40.56439731247202]]]}')
    }

    with mock.patch('carto_code_test.api.v1.blueprint.station.adapter') as mock_adapter:
        mock_adapter.get_spatial_data = mock.MagicMock()
        mock_adapter.get_spatial_data.return_value = True, [
            {
                'min': 0.152562857307598,
                'population': 5319.23779296875,
                'station_id': 'aq_jaen'
            },
            {
                'min': 0.202771770881776,
                'population': 4353.13916015625,
                'station_id': 'aq_salvia'
            }]
        response_stats: Response = mock_server.post('/codetest/api/v1/station/statistics',
                                                    data=ujson.dumps(timeserie_payload))
        assert response_stats.status == '200 OK'
