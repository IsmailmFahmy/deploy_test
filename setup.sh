#! /bin/sh

if ! command -v python3 >/dev/null 2>&1
    then
    echo "python3 could not be found"
    exit 1
fi

if ! command -v docker >/dev/null 2>&1
    then
    echo "docker could not be found"
    exit 1
fi


docker compose up -d &&

source ./venv/bin/activate &&
python3 -m pip install -r requirements.txt &&
python3 ./main.py


