from django.shortcuts import render
from django.shortcuts import get_object_or_404, redirect
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import ShortURL
from .serializers import ShortURLSerializer

@api_view(['POST'])
def create_short_url(request):
    serializer = ShortURLSerializer(data=request.data, context={'request': request})
    if serializer.is_valid():
        obj = ShortURL(long_url=serializer.validated_data['long_url'])
        obj.save()
        return Response(ShortURLSerializer(obj, context={'request': request}).data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def redirect_short_url(request, code):
    url_obj = get_object_or_404(ShortURL, short_code=code)
    url_obj.clicks += 1
    url_obj.save()
    return redirect(url_obj.long_url)
