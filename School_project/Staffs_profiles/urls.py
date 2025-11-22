from django.urls import path
from . import views

urlpatterns = [
    path('staffs/', views.StaffProfileList.as_view(), name='staffs-profile-list'),
    path('staffs/<int:pk>/',views.StaffProfileDetail.as_view(), name='staff-detail'),
    path('staffs/search/', views.StaffProfileSearch.as_view(), name='staffs-profile-search'),
    ]