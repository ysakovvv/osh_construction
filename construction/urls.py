# construction/urls.py

from django.urls import path
from . import views

app_name = 'construction'

urlpatterns = [
    path('', views.home, name='home'),
    path('services/', views.service_list, name='service_list'),
    path('service/<int:service_id>/', views.service_detail, name='service_detail'),
    path('service/<int:service_id>/order/', views.create_order, name='create_order'),
    path('order/<int:order_id>/', views.order_detail, name='order_detail'),
    path('my-orders/', views.my_orders, name='my_orders'),

    # Профиль URL'дери
    path('profile/', views.profile_view, name='profile_view'),
    path('profile/edit/', views.profile_edit, name='profile_edit'),
    path('profile/delete-avatar/', views.profile_delete_avatar, name='profile_delete_avatar'),

    # Заказдарды башкаруу URL'дери - БУЛАРДЫ КОШУҢУЗ
    path('order/<int:order_id>/cancel/', views.order_cancel, name='order_cancel'),
    path('order/<int:order_id>/edit/', views.order_edit, name='order_edit'),
    path('order/<int:order_id>/repeat/', views.order_repeat, name='order_repeat'),
]