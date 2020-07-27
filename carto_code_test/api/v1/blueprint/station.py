# -*- coding: utf-8 -*-

from flask import Blueprint, request, jsonify

from carto_code_test.adapter.v1.station import StationAdapter

station_blueprint: Blueprint = Blueprint('station', __name__)
adapter: StationAdapter = StationAdapter()


@station_blueprint.route('/v1/station/statistics', methods=['POST'])
def get_statistics_data():
    """
        Manages /v1/station/statistics endpoint logic
        Responses:
            - 200 OK: the request is correct
            - 400 BAD REQUEST: there was a problem either with the request payload or the CARTO API
    """
    result, data = adapter.get_station_data(query='spatial', req=request)
    return jsonify(data), 400 if not result else 200


@station_blueprint.route('/v1/station/timeserie', methods=['POST'])
def get_timeserie_data():
    """
        Manages /v1/station/timeserie endpoint logic
        Responses:
            - 200 OK: the request is correct
            - 400 BAD REQUEST: there was a problem either with the request payload or the CARTO API
    """
    result, data = adapter.get_station_data(query='series', req=request)
    return jsonify(data), 400 if not result else 200
