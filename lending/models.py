from django.db import models

class Tool(models.Model):
    name = models.CharField(max_length=120)
    electric = models.BooleanField(default=False)
    blocked = models.BooleanField(default=False)

    def __str__(self):
        return self.name
