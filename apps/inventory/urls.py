from django.urls import path
from . import views
app_name = 'inventory'

urlpatterns = [
    path('furnitures/', views.FurnitureListView.as_view(), name='furnitures'),
    path('furnitures/create/', views.FurnitureCreateView.as_view(), name='furniture-create'),
    path('furnitures/update/<int:pk>/', views.FurnitureUpdateView.as_view(), name='furniture-update'),
    path('furnitures/details/<int:pk>/', views.FurnitureDetailView.as_view(), name='furniture-details'),
    path('furnitures/types/', views.InventoryItemListView.as_view(), name='furniture-types'),
    path('furnitures/types/create/', views.InventoryItemCreateView.as_view(), name='furniture-type-create'),
    path('furnitures/types/update/<int:pk>/', views.InventoryItemUpdateView.as_view(), name='furniture-type-update'),
    path('furnitures/qr-code/<int:pk>/', views.qr_furniture_view, name='furniture-qr-code'),

    path('electronics/', views.ElectronicListView.as_view(), name='electronics'),
    path('electronics/create/', views.ElectronicCreateView.as_view(), name='electronic-create'),
    path('electronics/update/<int:pk>/', views.ElectronicUptadeView.as_view(), name='electronic-update'),
    path('electronics/details/<int:pk>/', views.ElectronicDetailView.as_view(), name='electronic-details'),
    path('electronics/qr-code/<int:pk>/', views.qr_electronic_view, name='electronic-qr-code'),

    path('assignments/', views.AssignmentListView.as_view(), name='assignments'),
    path('assignments/furniture/<int:pk>/', views.AssignamentUpdateView.as_view(), name='assignment-update'),

]