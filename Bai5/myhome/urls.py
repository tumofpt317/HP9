from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("diem-den/<slug:slug>/", views.destination_detail, name="destination_detail"),
    path("lien-he/", views.contact, name="contact"),
    path("<slug:region_slug>/", views.region_view, name="region"),
]
