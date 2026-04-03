from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.utils import timezone

# Create your views here.

@api_view(['GET'])
def api_root(request):
    return Response({'message': 'Welcome to Bazaar@IITGN API'})

@api_view(['GET'])
def health_check(request):
    return Response({
        'status': 'OK',
        'timestamp': timezone.now()
    })
