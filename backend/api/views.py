from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.utils import timezone
from .models import Item
from .serializers import ItemSerializer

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

@api_view(['GET', 'POST'])
def get_items(request):
    if request.method == 'POST':
        serializer = ItemSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)

    category = request.GET.get('category')
    search = request.GET.get('search')

    items = Item.objects.all()

    if category:
        items = items.filter(category=category)

    if search:
        items = items.filter(title__icontains=search)

    serializer = ItemSerializer(items, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def get_item_detail(request, pk):
    try:
        item = Item.objects.get(pk=pk)
        serializer = ItemSerializer(item)
        return Response(serializer.data)
    except Item.DoesNotExist:
        return Response({'error': 'Item not found'}, status=404)
