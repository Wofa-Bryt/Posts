from django.db import models

# Create your models here.
class posts(models.Model):
    text = models.TextField(max_length=200)
    
    def __str__(self):
        return self.text[:50]
    