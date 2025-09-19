from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from .forms import ContactForm
from .forms import ReviewForm

# Create your views here.

def main_page(request):
    submitted = False
    form = ContactForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        submitted = True
        form = ContactForm()  # clears the form
    return render(request, 'main.html', {'form': form, 'submitted': submitted})




def about_page(request):
    return render(request, 'about.html')

def product_page(request):
    return render(request, 'product.html')

def website_page(request):
    return render(request, 'products/website.html')

def review_page(request):
    submitted = False
    form = ReviewForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        submitted = True
        form = ReviewForm()
    return render(request, 'reviews.html')