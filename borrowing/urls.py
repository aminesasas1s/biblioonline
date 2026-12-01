from django.urls import path
from . import views

urlpatterns = [
    path('', views.MyLoansView.as_view(), name='my_loans'),
    path('borrow/<int:pk>/', views.borrow_book, name='borrow_book'),
    path('return/<int:pk>/', views.return_book, name='return_book'),
]
