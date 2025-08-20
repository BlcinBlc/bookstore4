from django.db import models
from django.contrib.auth.models import User


class Genre(models.Model):
    name = models.CharField(max_length=100, verbose_name="Genre name")
    views = models.PositiveIntegerField(default=0, verbose_name="views")
    created = models.DateTimeField(auto_now_add=True, verbose_name="elon qilingan day")
    updated = models.DateTimeField(auto_now=True, verbose_name="yangilangan day")
    category = models.CharField(max_length=100, blank=True, null=True, verbose_name="Category")
    published = models.BooleanField(default=True, verbose_name="Published")
    image = models.ImageField(upload_to="genres/", blank=True, null=True, verbose_name="Rasm")

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['created']
        verbose_name = "Genre"
        verbose_name_plural = "Genres"

    # def __str__(self):
    #     return self.name
    #
    # class Meta:
    #     verbose_name="Kitob"
    #     verbose_name_plural = "Kitoblar"
    #     ordering = ["-created"]

class Book(models.Model):
    title = models.CharField(max_length=300)
    author = models.CharField(max_length=200, blank=True)
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE, related_name='books')
    published_date = models.DateField(null=True, blank=True)
    description = models.TextField(blank=True)
    cover = models.ImageField(upload_to='covers/', null=True, blank=True)

    def __str__(self):
        return self.title


class Comment(models.Model):
    book = models.ForeignKey("Book", on_delete=models.CASCADE, related_name="comments")
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Kommentariy {self.book.title}"

    class Meta:
        verbose_name = "Izoh"
        verbose_name_plural = "izohlar"



