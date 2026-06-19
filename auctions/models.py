from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    watchlist = models.ManyToManyField("Listing",blank=True)


class Category(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Listing (models.Model):
    title = models.CharField(  max_length=100)
    description = models.TextField()
    bid_base = models.DecimalField(max_digits=20 , decimal_places=2)
    owner = models.ForeignKey(User , on_delete=models.CASCADE)
    active = models.BooleanField(default=True)
    category = models.ForeignKey(Category,on_delete=models.SET_NULL,null=True,blank=True)


class Bid(models.Model):
    suggested_price = models.DecimalField(max_digits=20 , decimal_places=2)
    user = models.ForeignKey(User , on_delete=models.CASCADE)
    listing = models.ForeignKey(Listing , on_delete=models.CASCADE)
    timeofcreated = models.DateTimeField(auto_now_add=True)


class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    listing = models.ForeignKey(Listing, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)




