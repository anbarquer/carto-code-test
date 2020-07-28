# -*- coding: utf-8 -*-

from typing import Dict, List, Union

# Filters expected input data types
Filter = Union[str, List[str]]
RequestFilter = Dict[str, Filter]

# Check geom SRID with "select st_srid(the_geom) from aasuero.test_airquality_stations limit 1" (4326)
STATION_FILTERS: Dict[str, str] = {
    'date_start': 'measurements.timeinstant >= \'{date_start}\'',
    'date_end': 'measurements.timeinstant < \'{date_end}\'',
    'stations': 'measurements.station_id in {stations}',
    'geom': 'st_contains(st_geomfromtext(st_astext(st_geomfromgeojson(\'{geom}\')), 4326), stations_geom.the_geom)'
}


def add_station_filters(request_data: RequestFilter, filters: Dict[str, str]) -> str:
    """
        Create a sql filter using the request data. This filters can be requested with two args:
         - stations: if present it'll have a non empty list with stations identified by station_id column
         - geom: if present it'll have a geometry definition in geojson format
    """
    sql_filter: str = ''
    filters_params: Dict = request_data.copy()  # assure immutability

    for key, value in filters_params.items():
        if key in filters.keys():
            sql_filter += ' and ' + filters.get(key) if sql_filter else 'where ' + filters.get(key)

    # Inject the query parameters and return the filter
    return sql_filter.format(**filters_params)
