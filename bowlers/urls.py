from django.urls import path
from . import views

urlpatterns = [
    path('', views.showAll, name='showAll'),
    path('insert/', views.insertBowler, name='insertBowler'),
    path('delete/', views.deleteBowler, name='deleteBowler'),
    path('update/', views.updateBowler, name='updateBowler'),
]