from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=150)


    def __str__(self):
        return self.name



class Review(models.Model):
    name = models.CharField(max_length=200)
    
    def __str__(self):
        return self.name



class Book(models.Model):
    category = models.ManyToManyField(Category, related_name='books')
    title = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    review = models.ForeignKey(Review, on_delete=models.CASCADE, related_name='books', null=True)


    def __str__(self):
        return self.title
    
    
    
    
class Comment(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)



    def __str__(self):
        return self.text