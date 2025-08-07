from django.shortcuts import render
from rest_framework import generics
from .models import Urls
from .serializers import UrlsSerializer
# Create your views here.


class UrlList(generics.ListCreateAPIView):
    queryset = Urls.objects.all()
    serializer_class = UrlsSerializer
