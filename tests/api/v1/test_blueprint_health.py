# -*- coding: utf-8 -*-

from flask import Response


def test_status_endpoint(mock_server):
    """ If the server is running it returns a 200 OK status code """

    response: Response = mock_server.get('/codetest/api/v1/station/health')

    assert response.status == '200 OK'
