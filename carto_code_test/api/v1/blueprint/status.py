# -*- coding: utf-8 -*-

from flask import Blueprint, Response

status_blueprint: Blueprint = Blueprint('status', __name__)


@status_blueprint.route('/v1/status', methods=['GET'])
def service_ready():
    """
        API health check endpoint

        If the service is up and ready then it will return a 200 OK response
    """

    return Response(status=200)
