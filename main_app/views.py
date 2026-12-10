from django.shortcuts import render, redirect
from .models import Movie, Actor
from .forms import MovieForm, ActorForm
from django.views.generic import CreateView, ListView, DeleteView, UpdateView, DetailView


def homepage(request):
    return render(request,'homepage.html')



class MovieListView(ListView):
    model=Movie
    template_name='movie_list.html'
    context_object_name='movies'

class ActorListView(ListView):
    model=Actor
    template_name='actor_list.html'
    context_object_name='actors'


class MovieDetailView(DetailView):
    model=Movie
    template_name='movie_details.html'
    context_object_name='movie'
    pk_url_kwarg='id'

class ActorDetailView(DetailView):
    model=Actor
    template_name='actor_details.html'
    context_object_name='actor'
    pk_url_kwarg='id'

class MovieCreateView(CreateView):
    model=Movie
    template_name='movie_form.html'
    form_class=MovieForm
    success_url='/movies'

class ActorCreateView(CreateView):
    model=Actor
    template_name='actor_form.html'
    form_class=ActorForm
    success_url='/actors'

class MovieUpdateView(UpdateView):
    model=Movie
    template_name='movie_form.html'
    form_class=MovieForm
    success_url='/movies/'
    pk_url_kwarg='id'

class ActorUpdateView(UpdateView):
    model=Actor
    template_name='actor_form.html'
    form_class=ActorForm
    success_url='/actors/'
    pk_url_kwarg='id'

class MovieDeleteView(DeleteView):
    model=Movie
    success_url='/movies/'
    pk_url_kwarg='id'

class ActorDeleteView(DeleteView):
    model=Actor
    success_url='/actors/'
    pk_url_kwarg='id'


from django.contrib.auth.forms import UserCreationForm


class SignUpView(CreateView):
    template_name = "registration/signup.html"
    form_class = UserCreationForm
    success_url = "/auth/login"