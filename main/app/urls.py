from django.urls import path, include
from .views import main_page
from .views import product_page
from .views import about_page
from .views import website_page
from .views import review_page

urlpatterns = [
    path('', main_page, name="main"),
    path('products/', product_page, name='product'),
    path('about/', about_page, name='about'),
    path('website/', website_page, name='website'),
    path('reviews', review_page, name='reviews'),
]