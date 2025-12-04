from django.urls import path

from user import views

urlpatterns = [
    path('test/', views.TestView.as_view(), name='simple_view'),
]