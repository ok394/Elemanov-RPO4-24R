from django.db import models

class Category (models.Model):
    name = models.CharField("название категории", max_length=100)

    def __str__(self):
        return self.name
    
class Post(models.Model):
    title = models.CharField("заголовок поста", max_length=255)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Категория")
    image_url = models.CharField("url фото", max_length=500)
    content = models.TextField("Описание")
    created_at = models.DateTimeField("дата создания", auto_now_add=True)

    def __str__(self):
        return self.title
    
class Adv(models.Model):
    name = models.CharField("Название рекламы", max_length=255, default="Company name")
    image_url = models.CharField("url фото", max_length=500, default="url")

    def __str__(self):
        return self.name