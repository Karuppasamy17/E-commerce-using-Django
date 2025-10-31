from django.db import models
import datetime
import os
from django.contrib.auth.models import User

def getFileName(request,filename):
    now_time=datetime.datetime.now().strftime("%Y%m%d%H:%M:%S")
    new_filename="%s%s"%(now_time,filename)
    return os.path.join('uploads/',new_filename)

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100, null=False, blank=False, default="Unnamed Category")
    image=models.ImageField(upload_to=getFileName, null=True, blank=True)
    description=models.TextField(max_length=500,null=False,blank=False, default="No description available.")
    status=models.BooleanField(default=False,help_text="0-show,1-Hidden")
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name

class Product(models.Model):
    Category=models.ForeignKey(Category,on_delete=models.CASCADE,null=True, blank=True)
    name=models.CharField(max_length=100,null=False,blank=False,default="Unnamed Product")
    vendor=models.CharField(max_length=100,null=False,blank=False,default="Unnamed Vendor")
    product_image=models.ImageField(upload_to=getFileName, null=True, blank=True)
    quantity=models.IntegerField(null=False,blank=False)
    original_price=models.FloatField(null=False,blank=False)
    selling_price=models.FloatField(null=False,blank=False)
    description=models.TextField(max_length=500,null=False,blank=False,default="No description available")
    status=models.BooleanField(default=False,help_text="0-show,1-Hidden")
    trending=models.BooleanField(default=False,help_text="0-default,1-Trending")
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name
    
class cart(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    product_qty=models.IntegerField(null=False, blank=False)
    created_at=models.DateTimeField(auto_now_add=True)
    status=models.BooleanField(default=True)

    @property
    def total_cost(self):
        return self.product_qty*self.product.selling_price
    
class Wishlist(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)
    status=models.BooleanField(default=True)

class User_info(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    firstName=models.CharField(null=False,blank=False,max_length=100)
    secondName=models.CharField(null=False,blank=False,max_length=100)
    address=models.CharField(null=False,blank=False,max_length=200)
    created_at=models.DateTimeField(auto_now_add=True)


