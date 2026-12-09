from django.urls import path
from . import views


urlpatterns = [
   path('', views.homepage),
   path('movies/', views.movie_list),
   path('movies/<int:id>/', views.movie_details),
   path('movies/create/', views.create_movie),
   path('movies/<int:id>/edit/', views.update_movie),
   path('movies/<int:id>/delete/', views.delete_movie)
]
