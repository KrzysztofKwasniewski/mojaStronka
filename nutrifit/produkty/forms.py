from django import forms
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Produkt, Konsumpcja, TygodnioweZapotrzebowanie



class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class ProduktForm(forms.ModelForm):
    class Meta:
        model = Produkt
        fields = ['nazwa', 'kalorie', 'bialko', 'weglowodany', 'tluszcze']
        labels = {
             'nazwa': _('Nazwa'), 
             'kalorie': _('Kalorie'), 
             'bialko': _('Białko'), 
             'weglowodany': _('Węglowodany'), 
             'tluszcze': _('Tłuszcze'),
             }

#class KonsumpcjaForm(forms.ModelForm):
#    produkt = forms.ModelChoiceField(queryset=Produkt.objects.all(), widget=forms.Select)
#    ilosc_gramow = forms.FloatField()
#    podziel_na = forms.IntegerField(min_value=1, initial=1, required=False, help_text="Podziel składnik na (opcjonalne)")
#    wyszukiwane_slowo = forms.CharField(required=False, label="Wyszukaj produkt")

 #   class Meta:
#        model = Konsumpcja
 #       fields = ['produkt', 'ilosc_gramow', 'podziel_na']

class KonsumpcjaForm(forms.ModelForm):
    podziel_na = forms.IntegerField(initial=1, min_value=1, label="Podziel na")
    wyszukiwane_slowo = forms.CharField(required=False, label="Wyszukaj produkt")

    class Meta:
        model = Konsumpcja
        fields = ['wyszukiwane_slowo', 'produkt', 'ilosc_gramow']


class TygodnioweZapotrzebowanieForm(forms.ModelForm):
    tydzien = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))

    class Meta:
        model = TygodnioweZapotrzebowanie
        fields = ['tydzien', 'maks_kalorie']


class WyszukiwanieKonsumpcjiForm(forms.Form):
    zapytanie = forms.CharField(label='Wyszukaj konsumpcję', max_length=100)
