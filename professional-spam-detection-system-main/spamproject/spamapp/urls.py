from django.urls import path
from .views import home, SpamClassifierAPI

urlpatterns = [
    path('', home, name='home'),
    path('api/classify/', SpamClassifierAPI.as_view(), name='api_classify'),
]
