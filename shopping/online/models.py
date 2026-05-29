# from django.db import models

# # Create your models here.
# class Post(models.Model):
#     title = models.CharField(max_length=100)
#     image = models.ImageField(upload_to='images/')          
#     content = models.TextField()
#     created_at = models.DateTimeField(auto_now_add=True)    
#     updated_at = models.DateTimeField(auto_now=True)        

#     def __str__(self):
#         return self.title
# from django.db import models

# Create your models here.
# class Post(models.Model):
#     title = models.CharField(max_length=100)
#     brand = models.CharField(max_length=50, blank=True, null=True)
#     image = models.ImageField(upload_to='images/')          
#     content = models.TextField()
#     category=models.CharField(max_length=50,blank=True,null=True)
#     type=models.CharField(max_length=50,blank=True,null=True)
#     color = models.CharField(max_length=50,blank=True, null=True)
#     size = models.CharField(max_length=20,blank=True,null=True)
#     price=models.DecimalField(max_digits=10,decimal_places=2,blank=True,null=True)
#     created_at = models.DateTimeField(auto_now_add=True)    
#     updated_at = models.DateTimeField(auto_now=True)        
#     is_top_selling = models.BooleanField(default=False)
#     is_new_arrival = models.BooleanField(default=False)

#     def __str__(self):
#         return self.title
# models.py
from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=100)
    brand = models.CharField(max_length=50, blank=True, null=True)
    image = models.ImageField(upload_to='images/')          
    content = models.TextField()
    category = models.CharField(max_length=50, blank=True, null=True)
    type = models.CharField(max_length=50, blank=True, null=True)
    color = models.CharField(max_length=50, blank=True, null=True)
    size = models.CharField(max_length=20, blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)    
    updated_at = models.DateTimeField(auto_now=True)        
    is_top_selling = models.BooleanField(default=False)
    is_new_arrival = models.BooleanField(default=False)

    def __str__(self):
        return self.title


class TopSellingPost(Post):
    class Meta:
        proxy = True
        verbose_name = "Top Selling Post"
        verbose_name_plural = "Top Selling Posts"

class NewArrivalPost(Post):
    class Meta:
        proxy = True
        verbose_name = "New Arrival Post"
        verbose_name_plural = "New Arrival Posts"