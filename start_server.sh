#!/usr/bin/env bash

source .env
source ./bin/activate
gunicorn -c gunicorn.conf.py carto_code_test:app
