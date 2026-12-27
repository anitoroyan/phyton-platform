from django.contrib import admin
from django.urls import path, include, re_path
from django.http import HttpResponse

def maintenance(request, *args, **kwargs):
    return HttpResponse(
        "503 Service Unavailable",
        status=503
    )

urlpatterns = [
    re_path(r"^.*$", maintenance),
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path("", include("support.urls")),
]
