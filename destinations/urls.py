from django.urls import path
from . import views

urlpatterns = [
    # Template URLs
    path('', views.destination_list, name='destination_list'),
    path('destination/<int:pk>/', views.destination_detail, name='destination_detail'),
    path('destination/create/', views.destination_create, name='destination_create'),
    path('destination/<int:pk>/update/', views.destination_update, name='destination_update'),
    path('destination/<int:pk>/delete/', views.destination_delete, name='destination_delete'),
    
    # API URLs
    path('api/destinations/', views.DestinationListCreateAPIView.as_view(), name='api_destination_list'),
    path('api/destinations/<int:pk>/', views.DestinationRetrieveUpdateDestroyAPIView.as_view(), name='api_destination_detail'),
    path('api/images/<int:image_id>/delete/', views.delete_destination_image, name='api_delete_image'),
]