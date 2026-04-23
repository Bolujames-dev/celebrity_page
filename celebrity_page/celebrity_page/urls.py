"""
URL configuration for celebrity_page project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from pages import views as page_views
from gallery import views as gallery_views
from contacts import views as contact_views
from dashboard import views as dashboard_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Public pages
    path('', page_views.home, name='home'),
    path('about/', page_views.about, name='about'),
    path('contacts/', contact_views.contact, name='contacts'),
    path('gallery/', gallery_views.gallery, name='gallery'),
    path('contact/', include('contacts.urls')),
    path('dashboard/', include('dashboard.urls')),
    path('gallery/', include('gallery.urls')),

    # Staff section
    path('dashboard/', dashboard_views.dashboard_home, name='dashboard_home'),
    path('dashboard/add_photo/', dashboard_views.add_photo, name='add_photo'),

    # Authentication
    path('accounts/login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(template_name='registration/logged_out.html'), name='logout'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
