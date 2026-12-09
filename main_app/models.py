from django.db import models

class Movie(models.Model):
    name = models.CharField(max_length=100)
    minutes = models.IntegerField()

    def __str__(self):
        return f'{self.name} is {self.minutes} minutes long'

    class Meta:
        db_table='movie'