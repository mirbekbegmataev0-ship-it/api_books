from rest_framework import viewsets
from .models import Phon
from .serializers import PhonSerializer

class PhoneViewSet(viewsets.ModelViewSet):
    queryset = Phon.objects.all()
    serializer_class = PhonSerializer
