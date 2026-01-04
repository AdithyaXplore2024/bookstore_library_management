from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # Home page
    path('about/', views.about_us, name='about_us'),  # About page
    path('contact/', views.contact_us, name='contact_us'),  # This displays the contact form
    # Book-related paths
    path('books/', views.book_list, name='book_list'),  # List all books
    path('add/', views.add_book, name='add_book'),  # Add a new book
    path('rent/<int:book_id>/', views.rent_book, name='rent_book'),  # Rent a book
    path('rented/', views.rented_details, name='rented_details'),  # View rented book details
    path('update/<int:book_id>/', views.update_book, name='update_book'),  # Update book details
    path('delete/<int:book_id>/', views.delete_book, name='delete_book'),  # Delete a book
    path('books/return/<int:book_id>/', views.return_book, name='return_book'),  # Add this line
    # Add any other paths here
]

