from django.urls import path
from . import views

app_name = 'demo'

urlpatterns = [
    path('hello/', views.say_hi, name='welcome'),
    path('temperature/', views.temperature, name='temperature'),
    path('fruits/', views.loop_demo, name='loop'),
    path('',views.home, name='home'),
    path('about/',views.about, name='about'),
    path('contact/',views.contact, name='contact'),
    path('projects/',views.projects, name='projects'),
]
