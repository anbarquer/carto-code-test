# -*- coding: utf-8 -*-

from typing import Dict, List, Union

# Filters expected input data types
Filter = Union[str, List[str]]
RequestFilter = Dict[str, Filter]

# Check geom SRID with "select st_srid(the_geom) FROM aasuero.test_airquality_stations LIMIT 1" (4326)
_FILTERS: Dict[str, str] = {
    'range': 'measurements.timeinstant between \'{date_start}\' and \'{date_end}\'',
    'stations': 'measurements.station_id in {stations}',
    'geom': 'st_contains(st_geomfromtext(st_astext(st_geomfromgeojson(\'{geom}\')), 4326), stations_geom.the_geom)'
}


def add_filters(request_data: RequestFilter) -> str:
    """
        Create a sql filter using the request data. This filters can be requested with two args:
         - stations: if present it'll have a non empty list with stations identified by station_id column
         - geom: if present it'll have a geometry definition in geojson format
    """
    sql_filter: str = 'where ' + _FILTERS.get('range')
    filters_params: Dict = request_data.copy()  # assure immutability

    # PostgreSQL in operator syntax declare the list between parentheses: "where value in ('a', 'b')"
    if filters_params.get('stations') is not None:
        filters_params.update({
            'stations': str(tuple(request_data.get('stations'))).replace(',)', ')')
        })

    for key, value in filters_params.items():
        if key in _FILTERS.keys():
            sql_filter += ' and ' + _FILTERS.get(key)

    # Inject the query parameters and return the filter
    return sql_filter.format(**filters_params)
