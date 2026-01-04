from django.shortcuts import render, redirect, get_object_or_404
from datetime import datetime  # Import datetime if not already imported
from django.contrib import messages
from .models import Book, Rent
from .forms import BookForm
from datetime import timedelta
from django.utils import timezone
from django.shortcuts import render
from .models import Book
from django.utils import timezone


# View to add a new book
def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Book added successfully!')
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'books/add_book.html', {'form': form})

# View to list all books
def book_list(request):
    books = Book.objects.all()
    return render(request, 'books/book_list.html', {'books': books})


# View to rent a book
def rent_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    return_date = None  # Initialize return_date

    if request.method == 'POST':
        renter_name = request.POST.get('renter_name')  # Get the renter's name from the form
        if book.available_copies > 0:
            due_date = timezone.now() + timedelta(days=7)  # Set due date to 7 days from today

            # Calculate the return date (e.g., 14 days from today)
            return_date = datetime.now() + timedelta(days=14)

            # Save the rent record (with a single instance creation)
            Rent.objects.create(
                book=book,
                renter_name=renter_name,
                rented_on=timezone.now(),
                due_date=due_date,
                returned_on=None
            )

            book.available_copies -= 1
            book.save()

            messages.success(request, f'You have rented "{book.title}" successfully!')
            return redirect('book_list')
        else:
            messages.error(request, f'Sorry, no available copies of "{book.title}" to rent.')

    context = {
        'book': book,
        'return_date': return_date
    }

    return render(request, 'books/rent_book.html', context)


# View to show rented books
def rented_details(request):
    rented_books = Rent.objects.select_related('book').all()  # Fetch related book info
    return render(request, 'books/rented_details.html', {'rented_books': rented_books})

# View to update a book
def update_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, 'Book updated successfully!')
            return redirect('book_list')
    else:
        form = BookForm(instance=book)
    return render(request, 'books/update_book.html', {'form': form, 'book': book})
     
# View to delete a book
def delete_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    if request.method == 'POST':
        book.delete()
        messages.success(
            request, 'Book deleted successfully!')
        return redirect('book_list')
    return render(request, 'books/delete_book.html', {'book': book})


def return_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    rent = Rent.objects.filter(book=book, returned_on__isnull=True).first()

    if rent:
        rent.returned_on = timezone.now()
        rent.save()

        if book.available_copies is not None:
            book.available_copies += 1
            book.save()

    return redirect('book_list')


# Home view
def home(request):
    return render(request, 'books/home.html')

# View for About Us page
def about_us(request):
    return render(request, 'books/about_us.html')


# View for displaying Contact Us page
def contact_us(request):
    return render(request, 'books/contact_us.html')


