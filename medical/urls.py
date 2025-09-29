from django.urls import path
from medical.views import *

urlpatterns = [
    path('', home, name='home'),
    path('about/',about, name='about'),
    path('services/', services, name='services'),
    path('blog/', blog, name='blog'),
    path('contact/', contact, name='contact'),
    path('career/', career, name='career'),
    path('appointment/', appointment, name='appointment'),
    path('room/book/', room_book, name='room_book')

]