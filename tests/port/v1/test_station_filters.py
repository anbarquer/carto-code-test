# -*- coding: utf-8 -*-

from typing import Dict

from carto_code_test.port.v1.util.filters import add_station_filters, STATION_FILTERS


def test_station_filters_ok():
    """ Test if the station SQL filters creation is correct """

    sql_filter: str = add_station_filters(request_data={}, filters=STATION_FILTERS)
    assert sql_filter == ''

    filters_data_stations: Dict[str, str] = {'stations': '(\'aq_nevero\')'}
    sql_filter = add_station_filters(request_data=filters_data_stations, filters=STATION_FILTERS)
    assert sql_filter == 'where measurements.station_id in (\'aq_nevero\')'

    filters_data_geom: Dict[str, str] = {
        'geom': '''{
            "type": "Polygon",
            "coordinates": [
                [
                    [-3.63289587199688,40.56439731247202],
                    [-3.661734983325005,40.55618117044514],
                    [-3.66310827434063,40.53583209794804],
                    [-3.6378740519285206,40.52421992151271],
                    [-3.6148714274168015,40.5239589506112],
                    [-3.60543005168438,40.547181381686634],
                    [-3.63289587199688,40.56439731247202]
                ]
            ]} '''
    }
    sql_filter = add_station_filters(request_data=filters_data_geom, filters=STATION_FILTERS)
    assert sql_filter == '''where st_contains(st_geomfromtext(st_astext(st_geomfromgeojson('{
            "type": "Polygon",
            "coordinates": [
                [
                    [-3.63289587199688,40.56439731247202],
                    [-3.661734983325005,40.55618117044514],
                    [-3.66310827434063,40.53583209794804],
                    [-3.6378740519285206,40.52421992151271],
                    [-3.6148714274168015,40.5239589506112],
                    [-3.60543005168438,40.547181381686634],
                    [-3.63289587199688,40.56439731247202]
                ]
            ]} ')), 4326), stations_geom.the_geom)'''

    filters_data_start: Dict[str, str] = {'date_start': '2016-10-02'}
    filters_data_end: Dict[str, str] = {'date_end': '2016-11-02'}
    filters_data_range: Dict[str, str] = {
        'date_start': '2016-10-02',
        'date_end': '2016-11-02'
    }

    sql_filter = add_station_filters(request_data=filters_data_start, filters=STATION_FILTERS)
    assert sql_filter == 'where measurements.timeinstant >= \'2016-10-02\''

    sql_filter = add_station_filters(request_data=filters_data_end, filters=STATION_FILTERS)
    assert sql_filter == 'where measurements.timeinstant <= \'2016-11-02\''
    sql_filter = add_station_filters(request_data=filters_data_range, filters=STATION_FILTERS)
    assert sql_filter == \
        'where measurements.timeinstant >= \'2016-10-02\' and measurements.timeinstant <= \'2016-11-02\''

    filters_data_multiple: Dict[str, str] = {
        'date_start': '2016-10-02',
        'date_end': '2016-11-02',
        'stations': '(\'aq_nevero\')'
    }

    sql_filter = add_station_filters(request_data=filters_data_multiple, filters=STATION_FILTERS)
    assert sql_filter == (
        'where measurements.timeinstant >= \'2016-10-02\' '
        'and measurements.timeinstant <= \'2016-11-02\' and measurements.station_id in (\'aq_nevero\')'
    )
