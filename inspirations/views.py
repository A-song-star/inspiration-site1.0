

# Create your views here.
from django.shortcuts import render, get_object_or_404
from .models import Inspiration

def inspiration_list(request):
    """灵感列表页"""
    inspirations = Inspiration.objects.all()
    return render(request, 'inspirations/list.html', {'inspirations': inspirations})

def inspiration_detail(request, pk):
    """灵感详情页"""
    inspiration = get_object_or_404(Inspiration, pk=pk)
    return render(request, 'inspirations/detail.html', {'inspiration': inspiration})
from rest_framework import generics
from .serializers import InspirationSerializer

class InspirationListAPI(generics.ListAPIView):
    queryset = Inspiration.objects.all()
    serializer_class = InspirationSerializer

class InspirationDetailAPI(generics.RetrieveAPIView):
    queryset = Inspiration.objects.all()
    serializer_class = InspirationSerializer