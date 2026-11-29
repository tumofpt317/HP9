from django.urls import include, path

urlpatterns = [
    path("myhome/", include("myhome.urls")),
    path("", include("myhome.urls")),
]
