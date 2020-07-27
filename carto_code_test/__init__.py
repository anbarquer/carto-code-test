# -*- coding: utf-8 -*-

import importlib
from typing import Dict

import yaml
from flask import Flask
from flask_cors import CORS

from carto_code_test.config.path import PATHS

__version__ = '1.0.0'

# Init Flask instance
app: Flask = Flask(__name__)

# Deploy the selected endpoints
with open(PATHS['deploy'], 'r') as input_deployment_stream:
    deployment_data: Dict[str, str] = yaml.safe_load(input_deployment_stream)

    # Add allowed origins to avoid CORS restrictions
    CORS(app, resources={
        'r/{}/*'.format(deployment_data['service']): {
            'origins': deployment_data['allowed_origins']
        }
    })

    # Register the blueprints
    for bp in deployment_data['blueprint']:
        module = importlib.import_module(bp['module'])
        app.register_blueprint(getattr(module, bp['name']),
                               url_prefix='/{prefix}/api'.format(prefix=deployment_data['service']))


# Set the request headers and allowed origins to the server response
@app.after_request
def set_response_headers(response):
    return response
