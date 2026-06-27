# ZeroDeploy example — Python/Django

A minimal single-page Django project. Detected via `manage.py` → `django` stack.
ZeroDeploy finds the project package by locating the directory that contains
`wsgi.py` (`helloproject/`) and runs `gunicorn helloproject.wsgi:application`
bound to `$PORT`.

```console
$ pip install -r requirements.txt
$ python manage.py runserver 0.0.0.0:8080   # run locally: http://localhost:8080
$ zerodeploy deploy <this-repo-url> --project my-gcp-project
```

No Dockerfile — ZeroDeploy generates one, injects gunicorn, and sets
`ALLOWED_HOSTS=*` so Cloud Run's generated hostname is accepted. `settings.py`
reads `ALLOWED_HOSTS` from the environment. **Tighten `ALLOWED_HOSTS` and supply
a real `SECRET_KEY` before using this for anything real.** This example
intentionally configures no database (deployed apps are stateless).
