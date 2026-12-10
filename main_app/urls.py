from django.urls import path
from . import views


urlpatterns = [
   path('', views.homepage),
   path('movies/', views.MovieListView.as_view()),
   path('movies/create/', views.MovieCreateView.as_view()),
   path('movies/<int:id>/', views.MovieDetailView.as_view()),
   path('movies/<int:id>/edit/', views.MovieUpdateView.as_view()),
   path('movies/<int:id>/delete/', views.MovieDeleteView.as_view()),
   path('actors/', views.ActorListView.as_view()),
   path('actors/create/', views.ActorCreateView.as_view()),
   path('actors/<int:id>/', views.ActorDetailView.as_view()),
   path('actors/<int:id>/edit/', views.ActorUpdateView.as_view()),
   path('actors/<int:id>/delete/', views.ActorDeleteView.as_view()),

   path('auth/sign-up/', views.SignUpView.as_view())
]
