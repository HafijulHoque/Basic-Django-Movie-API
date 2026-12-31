from django.urls import path

from movies import views

urlpatterns = [
    path("", views.get_all_movies),
    path("add/", views.add_movie),
    path("top/", views.get_top_movies),
    path("<int:id>/", views.get_movie),
    path("<int:id>/update/", views.update_movie),
    path("<int:id>/delete/", views.delete_movie),
]