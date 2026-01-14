from django.urls import path,include
from .views import BookViewSet, AuthorViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('books', BookViewSet)
router.register('authors', AuthorViewSet)



urlpatterns = [
    path('', include(router.urls)),
]