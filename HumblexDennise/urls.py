from django.urls import path
from .views import HomePageView, BintanaPageView

urlpatterns = [
    path('', HomePageView.as_view(), name='pintuan'),
    path('bintana/', BintanaPageView.as_view(), name='bintana'),
]