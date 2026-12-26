from django.db import models


class Person(models.Model):
    name = models.CharField()
    age = models.IntegerField()
    email = models.EmailField()

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField()
    price = models.FloatField()
    description = models.TextField()

    def __str__(self):
        return self.name
