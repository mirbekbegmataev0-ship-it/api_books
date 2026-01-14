from django.db import models

class Phon(models.Model):
    title = models.CharField(max_length=100)
    price = models.IntegerField(default=0)
    image = models.ImageField(upload_to='phon_images/', null=True, blank=True)

    def __str__(self):
        return self.title
