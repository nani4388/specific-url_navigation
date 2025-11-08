from django.urls import path
from it.views import *
app_name='it'
urlpatterns=[
    path('jaga/',jaga,name='jaga'),
]