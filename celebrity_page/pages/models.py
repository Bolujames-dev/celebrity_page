from django.db import models

class Biography(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()

    def _str_(self):
        return self.title
