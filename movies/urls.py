from django.urls import path
from . import views

urlpatterns = [
    path('', views.movie_list, name='movie_list'),
    path('movie/<int:pk>/', views.movie_detail, name='movie_detail'),
    path('movie/add/', views.movie_create, name='movie_create'),
    path('movie/<int:pk>/edit/', views.movie_update, name='movie_update'),
    path('movie/<int:pk>/delete/', views.movie_delete, name='movie_delete'),
    path('movie/<int:movie_pk>/review/add/', views.review_create, name='review_create'),
    path('review/<int:pk>/delete/', views.review_delete, name='review_delete'),
    path('register/', views.register, name='register'),
    path('watchlist/', views.watchlist_view, name='watchlist'),
    path('watchlist/add/<int:pk>/', views.add_to_watchlist, name='add_to_watchlist'),
    path('watchlist/remove/<int:pk>/', views.remove_from_watchlist, name='remove_from_watchlist'),
    path('watchlist/edit/<int:pk>/', views.edit_watchlist_item, name='edit_watchlist_item'),
    path('movies/clear/', views.clear_all_movies, name='clear_all_movies'),
]
