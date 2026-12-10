from django.db import models

class Movie(models.Model):
    name = models.CharField(max_length=100)
    minutes = models.IntegerField()

    def __str__(self):
        return f'{self.name}'

    class Meta:
        db_table='movie'

class Actor(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.first_name} {self.last_name}'

    class Meta:
        db_table= 'actors'