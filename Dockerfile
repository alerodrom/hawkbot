FROM python:3.10

ENV PYTHONUNBUFFERED 1
ARG PROJECTDIR=/srv
ENV PYTHONPATH="/srv"

RUN apt-get update -y
RUN apt-get upgrade -y
RUN apt-get install -y \
    build-essential \
    libssl-dev \
    libffi-dev \
    python3-dev \
    --no-install-recommends
RUN apt-get clean

RUN rm -rf /var/lib/apt/lists/*

WORKDIR ${PROJECTDIR}

RUN pip install --upgrade pip

COPY . ${PROJECTDIR}
RUN chmod +x /srv/app-entrypoint.sh

RUN pip install -r requirements/requirements.txt

ENTRYPOINT ["/srv/app-entrypoint.sh"]