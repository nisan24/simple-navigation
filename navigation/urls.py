from django.urls import path
from . views import about, contact, submit_form, django_form

urlpatterns = [
    path('about/<int:id>/', about, name='about'),
    path('contact/', contact, name='contact'),
    path("form/", submit_form, name="form"),
    path("django_form/", django_form, name= "django_form"),
    
]