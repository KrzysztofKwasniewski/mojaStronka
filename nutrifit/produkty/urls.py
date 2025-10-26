from django.urls import path, include
from django.contrib.auth import views 


from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('dodaj_produkt/', views.dodaj_produkt, name='dodaj_produkt'),
    path('edytuj_produkt/<int:produkt_id>/', views.edytuj_produkt, name='edytuj_produkt'),
    path('dodaj_konsumpcje/', views.dodaj_konsumpcje, name='dodaj_konsumpcje'),
    path('edytuj_konsumpcje/<int:konsumpcja_id>/', views.edytuj_konsumpcje, name='edytuj_konsumpcje'),
    path('usun_konsumpcje/<int:konsumpcja_id>/', views.usun_konsumpcje, name='usun_konsumpcje'),
    path('tygodniowe_podsumowanie/', views.tygodniowe_podsumowanie, name='tygodniowe_podsumowanie'),
    path('zaplanuj_tydzien/', views.zaplanuj_tydzien, name='zaplanuj_tydzien'),
    path('dodaj_ponownie/<int:konsumpcja_id>/', views.dodaj_ponownie, name='dodaj_ponownie'),
    path('usun_konsumpcje/<int:konsumpcja_id>/', views.usun_konsumpcje, name='usun_konsumpcje'),
    path('wyszukaj_konsumpcje/', views.wyszukaj_konsumpcje, name='wyszukaj_konsumpcje'),
    path('wykres', views.wykres, name='wykres'),
    path('test_language/', views.test_view, name='test_language'),
]