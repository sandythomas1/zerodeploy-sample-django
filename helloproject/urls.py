"""URL configuration for the ZeroDeploy Django example."""

from django.http import HttpResponse
from django.urls import path


def index(_request) -> HttpResponse:
    return HttpResponse("Hello from ZeroDeploy — Django\n", content_type="text/plain")


urlpatterns = [
    path("", index),
]
