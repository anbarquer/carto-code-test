FROM python:latest
ARG APP_FOLDER=./carto-code-test
ARG DEBIAN_FRONTEND=noninteractive

COPY . $APP_FOLDER
WORKDIR $APP_FOLDER
RUN pip3 install --upgrade pip
RUN pip3 install -r requirements.txt

EXPOSE 5000
ENTRYPOINT ["./start_server.sh"]
