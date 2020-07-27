# -*- coding: utf-8 -*-

# Body data jsonschema definitions
# more info: https://json-schema.org/understanding-json-schema/reference/index.html

# /v1/station/statistics
_STATISTICS = {
    'POST': {
        'type': 'object',
        'required': ['date_start', 'date_end', 'measure', 'variable'],
        'properties': {
            'date_start': {'type': 'string', 'format': 'date'},
            'date_end': {'type': 'string', 'format': 'date'},
            'measure': {'type': 'string', 'enum': ['avg', 'min', 'max']},
            'variable': {'type': 'string', 'enum': ['so2', 'no2', 'co', 'o3', 'pm10', 'pm2_5']},
            'stations': {
                'type': 'array',
                'items': {'type': 'string'}
            },
            'geom': {'type': 'string', 'minLength': 1},
        }
    }
}

# /v1/station/timeserie
_TIMESERIE = {
    'POST': {
        'type': 'object',
        'required': ['date_start', 'date_end', 'measure', 'variable', 'interval'],
        'properties': {
            'date_start': {'type': 'string', 'format': 'date'},
            'date_end': {'type': 'string', 'format': 'date'},
            'measure': {'type': 'string', 'enum': ['avg', 'min', 'max']},
            'variable': {'type': 'string', 'enum': ['so2', 'no2', 'co', 'o3', 'pm10', 'pm2_5']},
            'interval': {'type': 'string', 'enum': ['hour', 'day', 'week']},
            'stations': {
                'type': 'array',
                'items': {'type': 'string'}
            },
            'geom': {'type': 'string', 'minLength': 1},
        }
    }
}

SCHEMA = {
    'timeserie': _TIMESERIE,
    'statistics': _STATISTICS
}
