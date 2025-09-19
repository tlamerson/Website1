from django.db import models

# Create your models here.

class ContactSubmission(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

class ReviewForm(models.Model):
    name = models.CharField(max_length=55)
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)], default=5)
    message = models.CharField(max_length=250)