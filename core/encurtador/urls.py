from django.urls import path
from .urls_views import UrlList
urlpatterns = [
    path('url/', urls_views.UrlList, name='url'),
]
