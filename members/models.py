from django.db.models import OneToOneField
from django.utils.http import MAX_URL_LENGTH
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.core.validators import FileExtensionValidator
from django.utils.text import slugify

# Create your models here.

class Author(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=150)
    author = models.ManyToManyField(Author, related_name="books")
    isbn = models.CharField(max_length=13, unique=True, null=True, blank=True)
    category = models.CharField(max_length=100, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    cover_url = models.URLField(max_length=500, blank=True)
    pdf_file = models.FileField(upload_to='books/', blank=True, validators=[FileExtensionValidator(['pdf'])])

    def __str__(self):
        return self.title

class Characteristic(models.Model):
    name = models.CharField(max_length=80, unique=True)
    slug = models.SlugField(max_length=150, unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.name) or 'characteristic'
            slug = base
            i = 1
            while Characteristic.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base}-{i}"
                i += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class BookDetails(models.Model):
    book = models.OneToOneField(Book, on_delete=models.CASCADE, related_name="details")
    summary = models.TextField(null=True, blank=True)
    difficulty_level = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(10)], null=True, blank=True)
    learning_outcomes = models.JSONField(default=list, blank=True)
    characteristics = models.ManyToManyField("Characteristic", blank=True, related_name="books_details")



