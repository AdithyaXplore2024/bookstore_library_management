# books/models.py
from django.db import models
from django.utils import timezone
from datetime import timedelta  # Make sure to import timedelta

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    available_copies = models.IntegerField(default=0)

    def __str__(self):   
        return self.title

class Rent(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    renter_name = models.CharField(max_length=100, default='Unknown')  # Add default value here
    rented_on = models.DateTimeField(default=timezone.now)
    due_date = models.DateTimeField(default=timezone.now() + timedelta(days=7))  # Set default as a callable
    returned_on = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.book.title} - Rented on {self.rented_on}"

# Define a function to calculate the due date
def get_due_date():
    return timezone.now() + timedelta(days=7)

class Rent(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    renter_name = models.CharField(max_length=100, default='Unknown')  # Add default value here
    rented_on = models.DateTimeField(auto_now_add=True)
    due_date = models.DateTimeField(default=get_due_date)  # Use the callable function here
    returned_on = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.book.title} - Rented on {self.rented_on}"



