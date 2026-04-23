from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_home, name='dashboard_home'),
    path('addphoto/', views.add_photo, name='addphoto'),

    # Messages
    path('messages/', views.messages_view, name='messages'),
    path('messages/<int:message_id>/approve/', views.approve_message, name='approve_message'),
    path('messages/<int:message_id>/reject/', views.reject_message, name='reject_message'),

    # Biography
    path('bio/edit/', views.edit_bio, name='edit_bio'),

    # Stats
    path('stats/', views.dashboard_stats, name='dashboard_stats'),
]
