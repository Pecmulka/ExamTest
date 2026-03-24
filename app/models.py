from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=100)
    year = models.IntegerField()
    authors = models.ManyToManyField(Author)

    def __str__(self):
        return self.title
