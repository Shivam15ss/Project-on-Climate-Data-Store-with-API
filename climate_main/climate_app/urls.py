from django.urls import path
from . import views

urlpatterns = [
    path("climate/", views.climate_list, name="climate_list"),
    path("download/", views.download_climate, name="download_climate"),
]
