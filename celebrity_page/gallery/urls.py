from django.urls import path
from . import views

urlpatterns = [
    path('gallery/', views.gallery, name='gallery'),
    path('gallery/add/', views.add_photo, name='add_photo'),
    path('gallery/<int:photo_id>/edit/', views.edit_photo, name='edit_photo'),
    path('gallery/<int:photo_id>/delete/', views.delete_photo, name='delete_photo'),
]
