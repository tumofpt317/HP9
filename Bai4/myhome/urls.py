from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("lien-he/", views.contact, name="contact"),
    path("<slug:region_slug>/", views.region_view, name="region"),
]
