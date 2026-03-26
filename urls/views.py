from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import redirect, get_object_or_404
from .models import URL
from .serializers import URLSerializer


@api_view(['POST'])
def create_short_url(request):
    serializer = URLSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)

@api_view(['GET'])
def redirect_url(request, short_code):
    url = get_object_or_404(URL, short_code=short_code)
    url.clicks += 1
    url.save()
    return redirect(url.long_url)

@api_view(['GET'])
def list_urls(request):
    urls = URL.objects.all()
    serializer = URLSerializer(urls, many=True)
    return Response(serializer.data)





