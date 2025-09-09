from django.db import models

class Menu(models.Model):
    name = models.CharField(max_length=50, unique=True)
    verbose_name= models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class MenuItem(models.Model):
    menu = models.ForeignKey(Menu, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    parent = models.ForeignKey(
        "self",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="children"
    )
    url = models.CharField(max_length=200, null=True, blank=True)

    def __str__(self):
        return self.title
    
    def get_full_url(self):
        if self.parent:
            return f'{self.parent.get_full_url()}/{self.url}'
        return self.url
    