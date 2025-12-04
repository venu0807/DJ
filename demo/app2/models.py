from django.db import models
from django.contrib.auth.models import User, AbstractUser, BaseUserManager



# class CustomUserManager(BaseUserManager):

#     def create_user(self, email, password=None, **extra_fields):
#         if not email:
#             raise ValueError('The Email is Must')
#         email = self.normalize_email(email)
#         user = self.model(email=email, *extra_fields)
#         user.set_password(password)
#         user.save(using = self._db)
#         return user
    
#     def create_superuser(self, email, password=None, **extra_fields):
#         extra_fields.setdefault('is_stuff', True)
#         extra_fields.setdefault('is_superuser', True)

#         if extra_fields.get('is_stuff') is not True:
#             raise ValueError('superuser must have is_stuff =True')
#         if extra_fields.get('is_superuser') is not True:
#             raise ValueError('superuser must have is_superuser =True')
        
#         return self.create_user(email, password, **extra_fields)
    



# class CustomUser(AbstractUser):
#     email = models.EmailField(unique=True)




#     username = None
#     USERNAME_FIELD = 'email'
#     REQUIRED_FIELDS = []


#     objects = CustomUserManager()

#     def __str__(self):
#         return self.email
    


# from  django.db.models.signals import post_save
# from django.dispatch import receiver
# from rest_framework.authtoken.models import Token


# @receiver(post_save, sender=CustomUser)
# def create_auth_token(sender, instance=None, created=False, **kwargs):
#     if created:
#         Token.objects.create(user=instance)













class Book(models.Model):
    name = models.CharField(max_length = 50)
    price = models.IntegerField()


    def __str__(self):
        return self.name
    


class Product(models.Model):
    name = models.CharField(max_length = 50)
    desc = models.TextField(help_text = 'enter something about the product')
    price = models.IntegerField()
    offer = models.BooleanField(default = False)
    rating = models.FloatField(default=5, null=True, blank=True)
    email = models.EmailField(help_text = 'enter some valid email')


    def  __str__(self):
        return self.name
    
    @property
    def detail(self):
        return self.name + ' Company'
    
    @property
    def deduts(self):
        if self.offer:
            return self.price - 3000
        else:
            return self.price
        
    
    # def save(self, *args, **kwargs):
    #     self.price = self.price - 1000
    #     self.offer = True
    #     super(Product, self).save(*args, **kwargs)
    

class ProductImage(models.Model):
    product_id = models.ForeignKey(Product, on_delete = models.CASCADE)
    image = models.FileField(upload_to='product_images')


     

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.ForeignKey(Product, on_delete = models.CASCADE)
    qty = models.IntegerField()

    def __str__(self):
        return f"{self.user} - {self.name}"
    




class Employee(models.Model):
    name = models.CharField(max_length = 50)
    age = models.IntegerField()
    email = models.EmailField()

    class Meta:
        db_table = "user_data"
        ordering = ["age"]
        verbose_name_plural = "Participant"
        unique_together =["name", "email"]
        constraints = [models.CheckConstraint(check=models.Q(age__gte = 18), name="age should be more than 18")]
    




class Object(models.Model):
    name = models.CharField(max_length = 50)
    desc = models.TextField(help_text = 'enter something about the product')
    price = models.IntegerField()