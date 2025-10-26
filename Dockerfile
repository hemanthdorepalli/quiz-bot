FROM python:3.11

ENV DockerHOME=/app/

RUN mkdir -p $DockerHOME

WORKDIR $DockerHOME

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

RUN pip install --upgrade pip

COPY . $DockerHOME


RUN apt-get update && apt-get install -y dos2unix
RUN dos2unix run_server.sh

RUN pip install -r requirements.txt
RUN chmod +x run_server.sh
