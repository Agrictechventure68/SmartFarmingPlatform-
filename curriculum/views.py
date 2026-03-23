from rest_framework import viewsets, filters
from .models import Curriculum
from .serializers import CurriculumSerializer


class CurriculumViewSet(viewsets.ModelViewSet):
    queryset = Curriculum.objects.all()
    serializer_class = CurriculumSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'level']           # Make sure your Curriculum model has 'title' and 'level'
    ordering_fields = ['created_at', 'title']   # Make sure 'created_at' exists