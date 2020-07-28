# -*- coding: utf-8 -*-

import ujson
from flask import Response


def test_station_empty_payload(mock_server):
    """ The body payload doesn't have the expected format """

    response: Response = mock_server.post('/codetest/api/v1/station/statistics',
                                          data=ujson.dumps({}))
    assert response.status == '400 BAD REQUEST'

    response: Response = mock_server.post('/codetest/api/v1/station/timeserie',
                                          data=ujson.dumps({}))

    assert response.status == '400 BAD REQUEST'
