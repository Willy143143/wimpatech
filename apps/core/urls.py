from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('feedback/submit/', views.submit_feedback, name='submit_feedback'),
    path('newsletter/subscribe/', views.subscribe_newsletter, name='subscribe_newsletter'),
    path('newsletter/unsubscribe/<str:token>/', views.unsubscribe_newsletter, name='unsubscribe_newsletter'),
]