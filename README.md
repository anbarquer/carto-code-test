![CI](https://github.com/anbarquer/carto-code-test/workflows/CI/badge.svg)

# CARTO Back-end Engineer Technical Test

 * Free software: MIT license
 * Requirements: https://gist.github.com/alasarr/49451c6382c98c84c972a1a2683e739e

## Features

* Get the stations measurement and population values.
* Get the stations measurement values during a time period.
* You can filter your data:
    * Using station identifiers.
    * Using a GeoJSON.

## API reference

### GET ``/codetest/api/v1/station/health``

The service is up and running ready to accept requests.

#### Responses

* 200 OK: The service is available.

### POST ``/codetest/api/v1/station/statistics``

**Body**: _required_. The statistics filters and parameters.

```
{
    "date_start": "2016-10-02",
    "date_end": "2016-10-03",
    "measure": "avg",
    "variable": "pm10",
    "stations": ["aq_jaen", "aq_salvia"],
            "geom":"{\"type\":\"Polygon\",\"coordinates\":
                [[[-3.63289587199688,40.56439731247202],[-3.661734983325005,40.55618117044514],
                [-3.66310827434063,40.53583209794804],[-3.6378740519285206,40.52421992151271],
                [-3.6148714274168015,40.5239589506112],[-3.60543005168438,40.547181381686634],
                [-3.63289587199688,40.56439731247202]]]}"
}
```

#### Responses

* 200 OK: Returns a JSON with all the required statistics data.
```
[
    {
        "avg": 26.6982765662561,
        "population": 5319.23779296875,
        "station_id": "aq_jaen"
    },
    {
        "avg": 26.7156201041749,
        "population": 4353.13916015625,
        "station_id": "aq_salvia"
    }
]
```
* 400 BAD REQUEST:  When there is a failure in the request format or the
  payload can't be unmarshaled.

### POST ``/codetest/api/v1/station/timeserie``

**Body**: _required_. The timeseries filters and parameters.

```
    {
        "date_start": "2016-10-02",
        "date_end": "2016-10-03",
        "measure": "min",
        "variable": "co",
        "interval": "day",
        "stations": ["aq_jaen", "aq_salvia"],
        "geom":"{\"type\":\"Polygon\",\"coordinates\":
                [[[-3.63289587199688,40.56439731247202],[-3.661734983325005,40.55618117044514],
                [-3.66310827434063,40.53583209794804],[-3.6378740519285206,40.52421992151271],
                [-3.6148714274168015,40.5239589506112],[-3.60543005168438,40.547181381686634],
                [-3.63289587199688,40.56439731247202]]]}"
    }
```

#### Responses

* 200 OK: Returns a JSON with all the required timeserie data.
```
    [
        {
            "min": 0.152562857307598,
            "station_id": "aq_jaen",
            "day": 2
        },
        {
            "min": 0.202771770881776,
            "station_id": "aq_salvia",
            "day": 2
        }
    ]
```

* 400 BAD REQUEST: When there is a failure in the request format or the
  payload can't be unmarshaled.

## Development

### Prerequisites

* Python v3.8.X interpreter - [Install Python on Linux](https://phoenixnap.com/kb/how-to-install-python-3-ubuntu)
* If you want to use Docker - [Install Docker on Linux](https://docs.docker.com/install/linux/docker-ce/ubuntu/)

### Makefile recipes

* **help:** Display help message.
* **debug:** Debug Makefile itself.
* **dockerize:** Build Docker image.
* **docker-run:** Run Docker image in localhost.
* **lint:** Check code style.
* **test:** Run tests with.
* **coverage:** Run code coverage.
* **dependencies:** Install dependencies.

### Environment variables

You must set the environment variables in the ``.env`` file located in the root folder:

```
    export SERVER_IP=0.0.0.0
    export SERVER_PORT=5000
```

### Local setup

If you want to set up this API in your local system:

```
    make dependencies
    source bin/activate
```

This recipe sets the a local Python virtualenv in your local system. Then you can run the test development
server running export ``export FLASK_APP=./carto_code_test/app.py && flask run``

If everything was set correctly then you'll see a message like this:

```
 * Serving Flask app "./carto_code_test/app.py"
 * Environment: production
   WARNING: This is a development server. Do not use it in a production deployment.
   Use a production WSGI server instead.
 * Debug mode: off
 * Running on http://127.0.0.1:5000/ (Press CTRL+C to quit)
```

### Docker setup

In order to use a dockerized version for this API you must do the following:

```
    make dockerize
    make docker-run
```

This recipes build the Docker image and then runs it in detached mode.
If everything goes well then you can see the image status running ``docker ps``

```
    CONTAINER ID        IMAGE               COMMAND               CREATED             STATUS              PORTS                    NAMES
    1a1f4afdf00c        carto_code_test     "./start_server.sh"   17 seconds ago      Up 16 seconds       0.0.0.0:5000->5000/tcp   festive_curie
```

### Add a new endpoint

If you want to add a new endpoint you must to create the following files:

* Test suite file into ``/tests/api/<version>`` folder: mock everything you need and start coding.
* New blueprint file into ``/api/<version>/blueprint`` folder: define the blueprint. this will use one or more ports
* Define a new port in ``/port``: this instantiates the abstract port model with all the basic methods.
* Adapter on ``adapter.<version>``: will have all the validations and marshalling.

### Data validation

The validations on the received data are done via JSONSchema and the schemas are defined in Python
files in ``api/<version>/schema`` folder.

* SCHEMA:  Dictionary with the expected JSONSchema

Example:
```
    # /new endpoint
    The POST request accept a dictionary with a ID string key and an integer

    SCHEMA = {
        'POST': {
            'type': 'object',
            'required': ['ID'],
            'properties': {
                'ID': {'type': 'integer', 'minimum': 1}
            }
        }
    }
```

### Endpoint deployment process

There is a YAML file into the main folder ``deploy.yaml`` that allows to dynamically load endpoints for the service:
* service: The service name
* blueprint: blueprint object list with 2 properties:
    * name: blueprint object instance
    * module: file module where the blueprint is created
* allowed_origins: Allowed origins to configure CORS

Example:
Given a blueprint defined in the file ``app/service/api/v1/blueprint/user.py``

```
    from flask import Blueprint
    user_blueprint = Blueprint('user', __name__)
    ( ... )
```

The module will be ``app.service.api.v1.user`` and the blueprint instance is ``user_blueprint`` so the ``deploy.yaml``
file will be:

 ```
    service: service
    blueprint:
        - name: user_blueprint
          module: app.service.api.v1.user
          ( ... )
 ```

### Queries and filters

This project uses a simple filter system that allows to make dynamic SQL queries to the CARTO API.

#### Queries

Define your SQL queries in ``/port/<version>/queries``. If you want to set filters to it then you'll have to add a template string
tag ``{filters}``.

#### Filters

This filters will be defined by the request body payload so in order to add a new one you must set the
needed JSONSchema first in ``/api/<version>/schema``. Then you have to add a dictionary with the filters
key and SQL values (the keys must be the same as the body payload parameters).

## Server startup

### Local

If you're using your local environment:

```
    source .env
    gunicorn -c gunicorn.conf.py the_actual_api_package:app
```

Or you can use the ``start_server`` script:

```
    ./start_server.sh
```

If everything goes as expected you'll see a trace message like this:

```
    [2015-10-02 15:26:35 +0200] [28996] [INFO] Starting gunicorn 19.9.0
    [2015-10-02 15:26:35 +0200] [28996] [INFO] Listening at: http://localhost:5000 (28996)
    ( ... )
```

### Using Docker

If you're using Docker:

```
    docker build -t <image>
    docker run -d <image> -p <port>:<port>
```

Or you can use the Makefile recipes:

```
    make dockerize
    make docker-run
```

If everything goes as expected you'll see a trace message like this:

```
    source .env; \
    docker run -d -p 5000:5000 -t carto_code_test; \

    cc71d120363f4845c09ba2d3492750bdf9239286ce54d0790d603f9666e3e5b3
```

## Examples

Once you've started the server (either the local development server, the startup script or the
Docker container) you can test the API with the following example requests:

* Min ``so2`` by day from ``2016-11-02`` to ``2016-11-03`` for the required stations.

```
 curl -XPOST -H "Content-type: application/json" -d '{
       "date_start": "2016-11-02",
       "date_end": "2016-11-03",
       "measure": "min",
       "variable": "so2",
       "interval": "day",
       "stations": ["aq_salvia"]
       }' http://0.0.0.0:5000/codetest/api/v1/station/timeserie
```

* Max ``pm`` values and poblation from ``2016-10-02`` to ``2016-11-02`` for the required stations.

```
 curl -XPOST -H "Content-type: application/json" -d '{
       "date_start": "2016-10-02",
       "date_end": "2016-11-02",
       "measure": "max",
       "variable": "pm10",
       "stations": ["aq_salvia", "aq_jaen"]
       }' http://0.0.0.0:5000/codetest/api/v1/station/statistics
```

* Average ``co`` values and poblation from ``2016-11-02`` to ``2016-10-02`` for the required stations.

```
 curl -XPOST -H "Content-type: application/json" -d '{
       "date_start": "2016-11-02",
       "date_end": "2016-10-02",
       "measure": "avg",
       "variable": "co",
       "stations": ["aq_camino_del_sur", "aq_nevero", "aq_uam"]
       }' http://0.0.0.0:5000/codetest/api/v1/station/statistics
```

* Min ``pm25`` values and poblation from ``2016-09-02`` to ``2016-10-02`` for the required stations.

```
 curl -XPOST -H "Content-type: application/json" -d '{
       "date_start": "2016-11-02",
       "date_end": "2016-10-02",
       "measure": "min",
       "variable": "pm25",
       "stations": ["aq_camino_del_sur", "aq_nevero", "aq_uam"]
       }' http://0.0.0.0:5000/codetest/api/v1/station/statistics
```

## Authentication

### Authentication

* Using our own auth system:

We can create a database with users and provide endpoints to register, activate and get API tokens.
When a user request a new account it'll be created in the a table with an inactive state. The system will send an activation email.
When the user is registered and has its account activated you can request [JWT](https://pythonhosted.org/Flask-JWT/))
tokens to the auth endpoint and include those tokens in the requests.

* Using CARTO API:

You can use the provided [auth system by CARTO](https://carto.com/developers/auth-api/) to add an auth system.

### API usage billing

If we want to monitor all the API requests by the users we must add a log system that identifies the user and gathers the following
data:

* Queries per time period: The user can request a lot of queries that return a few bytes.
* Data returned per time period: The user can make fewer queries that return a lot of data.

Once you've collected and processed all this data you can apply a billing program to the user.

## License

This project is licensed under the MIT license - see the [LICENSE](LICENSE) file for details.


