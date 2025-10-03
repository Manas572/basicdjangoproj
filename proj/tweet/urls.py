from django.urls import path
from . import views

urlpatterns = [
    path("", views.tweetlist, name="tweet_list"),
    path("create/", views.tweet_create, name="tweet_create"),
    path("edit/<int:tweet_id>", views.tweet_edit, name="tweet_edit"),
    path("<int:tweet_id>/del/", views.tweet_del, name="tweet_del"),
    path("<int:tweet_id>/cmt/", views.tweet_cmt, name="tweet_cmt"),
    path("search/", views.tweet_search, name="tweet_search"),

]
