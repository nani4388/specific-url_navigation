from django.urls import path
from nonit.views import *
app_name='nonit'
urlpatterns=[
    path('thanu/',thanu,name='thanu'),
]