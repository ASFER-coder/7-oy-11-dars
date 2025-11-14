from django.db import models

# Create your models here.
class Movie(models.Model):
    name = models.CharField(max_length=30)
    janr_tanlash = [
        ('fantastik', 'Fantastik'),
        ('sarguzasht', 'Sarguzasht'),
        ('jangari', 'Jangari'),
    ]
    janr = models.CharField(max_length=30, choices=janr_tanlash)
    yil = models.IntegerField()
    author = models.CharField(max_length=30)

    def __str__(self):
        return f"{self.name} {self.author}"