# -*- coding: utf-8 -*-

from typing import Dict, List, Union

Filter = Union[str, List[str]]
RequestFilter = Dict[str, Filter]

_FILTERS: Dict[str, str] = {
    'range': 'measurements.timeinstant between \'{date_start}\' and \'{date_end}\'',
    'stations': 'measurements.station_id in {stations}',
    'geom': 'st_contains(st_geomfromgeojson(\'{geom}\'), stations_geom.the_geom)'
}


def generate_filters(request_data: RequestFilter) -> str:
    """"""
    sql_filter: str = 'where ' + _FILTERS.get('range')

    # PostgreSQL in operator syntax declare the list between parentheses: "where value in ('a', 'b')"
    if request_data.get('stations') is not None:
        request_data.update({
            'stations': str(tuple(request_data.get('stations')))
        })

    for key, value in request_data.items():
        if key in _FILTERS.keys():
            sql_filter += ' and ' + _FILTERS.get(key)

    # Inject the query parameters and return the filter
    return sql_filter.format(**request_data)

"""
from frozendict import frozendict
data = frozendict({'date_start': '2016-10-02', 'date_end': '2016-11-02', 'measure': 'avg', 'variable': 'so2', 'interval': 'week'})
"""
