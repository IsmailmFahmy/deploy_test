# Run App

```shell
$ docker compose up -d

$ source venv/bin/activate
$ python3 -m pip install -r requirements.txt
$ python3 main.py
```
or 
```shell
$ ./setup.sh
```

This runs a simple web app on **port 8080**.
It attempts to connect to a database on **port 3306** and shows the result on the webapp.
