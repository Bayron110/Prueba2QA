from django.db import models

class Prueba2(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    gender = models.CharField(max_length=20, blank=True, default="")
    country = models.CharField(max_length=100, blank=True, default="")
    city = models.CharField(max_length=100, blank=True, default="")
    phone = models.CharField(max_length=50, blank=True, default="")
    cell = models.CharField(max_length=50, blank=True, default="")
    birth_date = models.DateTimeField(null=True, blank=True)
    age = models.IntegerField(default=0)
    picture_large = models.URLField(blank=True, default="")
    picture_medium = models.URLField(blank=True, default="")
    picture_thumbnail = models.URLField(blank=True, default="")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"