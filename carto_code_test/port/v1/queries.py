# -*- coding: utf-8 -*-

from typing import Dict

# Base CARTO datasets URL
_BASE_URL: str = 'https://aasuero.carto.com:443/api/v2/sql?q='

# This query retuns some statistical values from a given measure. e.g: co, so2...
_STATS: str = '''
    select stations.station_id, {measure}({variable}) as {measure}
    from aasuero.test_airquality_measurements as measurements
    join aasuero.test_airquality_stations as stations
    on measurements.station_id = stations.station_id
    where measurements.timeinstant between '{date_start}' and '{date_end}'
    group by stations.station_id
    order by stations.station_id
'''

"""
    This query returns the same statistical values from the last query but it adds a population property from
    demographics dataset. To achieve this requirement we must add a the last query as subquery and join the result
    with the station and demographics geoms columns.
    spatial joins: http://postgis.net/workshops/postgis-intro/joins.html
"""
_SPATIAL: str = '''
    select station_data.station_id, {measure}, demographics.population
    from (
        select distinct measurements.station_id, {measure}(measurements.{variable}) as {measure}
        from aasuero.test_airquality_measurements as measurements
        join aasuero.test_airquality_stations as stations
        on measurements.station_id = stations.station_id
        where measurements.timeinstant between '{date_start}' and '{date_end}'
        group by measurements.station_id
        order by measurements.station_id
    ) as station_data
    join aasuero.test_airquality_stations as stations_geom
    on stations_geom.station_id = station_data.station_id
    join aasuero.esp_grid_1km_demographics as demographics
    on st_contains(demographics.the_geom, stations_geom.the_geom)
    order by station_data.station_id
'''

"""
    This query performs a subquery that generates all the timestamp values and group the measurements by
    variable name. We need the related station_id columns too so with add a join with the measurements dataset
    by date in order to have all the timestamp rows per each station
    generate_series: https://www.postgresql.org/docs/12/functions-srf.html
    date_trunc: https://www.postgresql.org/docs/12/functions-datetime.html
"""
_TIMESERIES: str = '''
    select distinct aggregated.ts, {measure}, measurements.station_id
    from (
        select timeseries.ts, {measure}(measurements.{variable}) as {measure}
        from (
            select generate_series ('{date_start}'::timestamp, '{date_end}'::timestamp, '1 {interval}'::interval) as ts
        ) as timeseries
        left join aasuero.test_airquality_measurements as measurements
        on date_trunc('{interval}', timeseries.ts) = date_trunc('{interval}', measurements.timeinstant)
        group by timeseries.ts
    ) as aggregated
    left join aasuero.test_airquality_measurements as measurements
    on date_trunc('{interval}', aggregated.ts) = date_trunc('{interval}', measurements.timeinstant)
    join aasuero.test_airquality_stations as stations_geom
    on stations_geom.station_id = measurements.station_id
    where measurements.timeinstant between '{date_start}' and '{date_end}'
    order by measurements.station_id, aggregated.ts
'''

QUERIES: Dict[str, str] = {
    'stats': _BASE_URL + _STATS,
    'spatial': _BASE_URL + _SPATIAL,
    'series': _BASE_URL + _TIMESERIES
}

q = _BASE_URL + 'select distinct station_id from aasuero.test_airquality_stations where station_id in (\'aq_ciudad_escolar\')'
