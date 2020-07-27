# -*- coding: utf-8 -*-

from flask import Blueprint, Response

health_blueprint: Blueprint = Blueprint('health', __name__)


@health_blueprint.route('/v1/station/health', methods=['GET'])
def service_ready():
    """
        Manages /v1/station/health endpoint logic
        If the service is up and ready then it will return a 200 OK response
    """

    return Response(status=200)
