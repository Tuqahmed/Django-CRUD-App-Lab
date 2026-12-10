from .models import Movie, Actor
from django import forms

class MovieForm(forms.ModelForm):
    class Meta:
        model=Movie
        fields=['name', 'minutes']

class ActorForm(forms.ModelForm):
    class Meta:
        model=Actor
        fields=['first_name', 'last_name', 'movie']