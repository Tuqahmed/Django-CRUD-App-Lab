from django.shortcuts import render, redirect
from .models import Movie
from .forms import MovieForm


def homepage(request):
    return render(request,'homepage.html')



def movie_list(request):
    movies = Movie.objects.all()
    return render(request,'movie_list.html',{'movies':movies})


def movie_details(request, id):
    movie = Movie.objects.get(id=id)
    return render(request,'movie_details.html', {'movie':movie})

def create_movie(request):
    if request.method == 'POST':
        form = MovieForm(request.POST)
        if form.is_valid():
            movie = form.save()
            return redirect('/movies')
    form = MovieForm()
    return render(request,'movie_form.html', {'form':form})

def update_movie(request, id):
    movie = Movie.objects.get(id=id)
    if request.method == 'POST':
        form = MovieForm(request.POST, instance=movie)
        if form.is_valid():
            movie = form.save()
            return redirect('/movies')
    form = MovieForm(instance=movie)
    return render(request,'movie_form.html', {'form':form})


def delete_movie(request, id):
    movie = Movie.objects.get(id = id)
    movie.delete()
    return redirect('/movies')
