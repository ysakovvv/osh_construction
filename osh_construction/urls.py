from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from construction import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('construction.urls')),

    # Өзүбүздүн login шаблонубузду көрсөтөбүз
    path('accounts/login/', auth_views.LoginView.as_view(template_name='users/login.html'), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),

    # Эгерде башка accounts URL'дер керек болсо
    # path('accounts/', include('django.contrib.auth.urls')),

    path('register/', views.register, name='register'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)