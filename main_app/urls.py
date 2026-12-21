# from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('guide/', views.guide),
    path('signup/', views.signup),
    path('dashboard/', views.dashboard),
    path('watches/', views.watch_list),
    path('watches/create/', views.WatchCreateView.as_view()),
    path('watches/<int:watch_id>/', views.watch_details),
    path('watches/<int:watch_id>/update/', views.update_watch),
    path('watches/<int:watch_id>/delete/', views.delete_watch),
    path('listings/', views.listing_list),
    path('listings/<int:listing_id>/', views.listing_details),
    path('watches/<int:watch_id>/listings/create/', views.listing_create),
    path('listings/<int:listing_id>/close/', views.close_listing),
    path('listings/<int:listing_id>/delete/', views.delete_listing),
    path('watches/<int:watch_id>/services/create/', views.add_service),
    path('watches/<int:watch_id>/services/<int:service_id>/delete/', views.delete_service),
]
