from django.urls import path
from . import views
from .views import BlogDetailView, BlogListView


urlpatterns = [
   path("", BlogListView.as_view(), name = "home"),
   path("post/<int:pk>/", BlogDetailView.as_view(), name = "post_detail"),
   # path("add/", views.add_post, name="add"),
   # path("author/", views.add_author, name="author")
]