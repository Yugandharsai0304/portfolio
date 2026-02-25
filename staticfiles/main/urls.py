from django.urls import path
from .views import *

app_name='main'

urlpatterns=[
    path('',home,name='home'),
    path('about/',about,name='about'),
    path('skills/',skills,name='skills'),
    path('projects/',projects,name='projects'),
    path('contact/',contact,name='contact'),
]