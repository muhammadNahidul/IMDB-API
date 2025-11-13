from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db.models import Avg

# Create your models here.


def unique_slugify(instance, new_slug=None):
    # slug = new_slug or slugify(instance.title)
    base= getattr(instance, 'title', None) or getattr(instance, 'name', None)

    if not base:
        raise ValueError("Instance must have a 'ttile' or 'name' attribute for slug")
    
    slug= new_slug or slugify(base)
    Klass = instance.__class__
    counter = 1

    # duplicate slug থাকলে counter যোগ করবে
    while Klass.objects.filter(slug=slug).exists():
        slug = f"{slugify(instance.title)}-{counter}"
        counter += 1

    return slug





class StreamPlatform(models.Model):
    name= models.CharField(max_length=50)
    slug= models.SlugField(max_length=100, unique=True, blank=True)
    about= models.CharField(max_length=50)
    website= models.URLField(max_length=100)

    def save(self,*args, **kwargs):
        if not self.slug:
            self.slug= unique_slugify(self)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
    
class WatchList(models.Model):
    title = models.CharField(max_length=50)
    storyline = models.CharField(max_length=600)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    platform = models.ForeignKey(StreamPlatform, on_delete=models.CASCADE, related_name='watchlist')
    avg_rating= models.FloatField(default=0)
    number_of_reviews= models.PositiveIntegerField(default=0)
    user= models.ForeignKey(User, on_delete=models.CASCADE)
    active = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)


    def update_rating(self):
        """Update average rating when new reviews are added"""
        reviews = self.reviews.all()  # corrected queryset
        self.number_of_reviews = reviews.count()
        self.avg_rating = reviews.aggregate(Avg('rating'))['rating__avg'] or 0
        self.save(update_fields=['avg_rating', 'number_of_reviews'])

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slugify(self)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.title

    
class Review(models.Model):
    watchlist = models.ForeignKey(WatchList, on_delete=models.CASCADE, related_name='reviews')
    rating = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    user= models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    description= models.CharField(max_length=200)
    active= models.BooleanField(default=True)
    created= models.DateTimeField(auto_now_add=True)
    updated= models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.watchlist.update_rating()

    def delete(self, *args, **kwargs):
        super().delete(*args, **kwargs)
        self.watchlist.update_rating()
        
    def __str__(self):
        return f"{self.rating} - {self.watchlist.title}"

