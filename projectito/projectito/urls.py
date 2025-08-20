
from django.contrib import admin
from pokemon import views as pokemon_views
from digimon import views as digimon_views
from bajoterra import views as bajoterra_views
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('pokedex/', pokemon_views.atrapalo, name='atrapalo'),
    path('timepokedex/', pokemon_views.date, name='date'),
    path('digimon/saludo/', digimon_views.saludo, name='saludo'),
    path('bajoterra/despedida/', bajoterra_views.despedida, name='despedida'),
]
