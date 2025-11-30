from django.urls import path
from . import views

urlpatterns = [
    path("", views.MovieListAPIView.as_view(), name = "movies"),
    path("<int:id>", views.MovieDetailAPIView.as_view(), name = "movie_details"),

]