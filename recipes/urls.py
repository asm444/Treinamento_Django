from recipes.views import home
from django.urls import path


urlpatterns = [
    path('sobre/', home),
    path('', home)
]
