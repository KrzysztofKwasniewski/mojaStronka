from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Produkt, Dzien, Konsumpcja, TygodnioweZapotrzebowanie
from .forms import ProduktForm, KonsumpcjaForm, TygodnioweZapotrzebowanieForm, UserRegistrationForm, WyszukiwanieKonsumpcjiForm
from django.db.models import Sum
from datetime import timedelta
from .models import Dzien, Konsumpcja

from django.utils import translation
import datetime


@login_required
def profile(request):
    return render(request, 'registration/profile.html')


def dodaj_ponownie(request, konsumpcja_id):
    konsumpcja = get_object_or_404(Konsumpcja, id=konsumpcja_id)
    dzien, created = Dzien.objects.get_or_create(data=datetime.date.today(), user=request.user)
    Konsumpcja.objects.create(
        produkt=konsumpcja.produkt,
        dzien=dzien,
        user=request.user,
        ilosc_gramow=konsumpcja.ilosc_gramow,
        kalorie=konsumpcja.kalorie,
        bialko=konsumpcja.bialko,
        weglowodany=konsumpcja.weglowodany,
        tluszcze=konsumpcja.tluszcze
    )
    return redirect('index')


def usun_konsumpcje(request, konsumpcja_id):
    konsumpcja = get_object_or_404(Konsumpcja, id=konsumpcja_id)
    konsumpcja.delete()
    return redirect('index')

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserRegistrationForm()
    return render(request, 'registration/register.html', {'form': form})


def zaplanuj_tydzien(request):
    if request.method == 'POST':
        print(request)
        form = TygodnioweZapotrzebowanieForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tygodniowe_podsumowanie')
    else:
        form = TygodnioweZapotrzebowanieForm()
    return render(request, 'produkty/zaplanuj_tydzien.html', {'form': form})


def tygodniowe_podsumowanie(request):
    tydzien_start = datetime.date.today() - timedelta(days=datetime.date.today().weekday())
    dni = Dzien.objects.filter(data__gte=tydzien_start).order_by('data')
    #tygodniowe_zapotrzebowanie = TygodnioweZapotrzebowanie.objects.filter(tydzien=tydzien_start).first()

    podsumowanie = []
    
    zjedzone_tygodniowe = 0
    wynik_tygodniowy = 0
    zaplanowane_kalorie_na_tydzien = 0
    for dzien in dni:
        total_kalorie = sum(k.kalorie for k in dzien.konsumpcja_set.all())
        wynik_dzien  = Dzien.maks_kalorie_dzien -total_kalorie
        zaplanowane_kalorie_na_tydzien += Dzien.maks_kalorie_dzien
        podsumowanie.append({
            'data': dzien.data,
            'total_kalorie': total_kalorie,
            'maks_kalorie_dzien': dzien.maks_kalorie_dzien,
            'wynik_dzien': wynik_dzien,
        })
        zjedzone_tygodniowe += total_kalorie
        wynik_tygodniowy += wynik_dzien
    
    bilans_ogolny = zaplanowane_kalorie_na_tydzien - zjedzone_tygodniowe
    podsumowanie.append({
        'zjedzone_tygodniowo': zjedzone_tygodniowe,
        'zaplanowane_kalorie_na_tydzien': zaplanowane_kalorie_na_tydzien,
        'bilans_ogolny': bilans_ogolny
    })

    return render(request, 'produkty/tygodniowe_podsumowanie.html', {'podsumowanie': podsumowanie})


def wyszukaj_konsumpcje(request):
    zapytanie = ''
    wyniki = []

    if request.method == 'GET':
        form = WyszukiwanieKonsumpcjiForm(request.GET)
        if form.is_valid():
            zapytanie = form.cleaned_data['zapytanie']
            wyniki = Konsumpcja.objects.filter(produkt__nazwa__icontains=zapytanie)
    else:
        form = WyszukiwanieKonsumpcjiForm()

    return render(request, 'produkty/wyszukaj_konsumpcje.html', {'form': form, 'zapytanie': zapytanie, 'wyniki': wyniki})


def dodaj_produkt(request):
    if request.method == 'POST':
        form = ProduktForm(request.POST)
        if form.is_valid():
            nazwa = form.cleaned_data['nazwa']
            produkt, created = Produkt.objects.get_or_create(nazwa=nazwa, defaults={
                'kalorie': form.cleaned_data['kalorie'],
                'bialko': form.cleaned_data['bialko'],
                'weglowodany': form.cleaned_data['weglowodany'],
                'tluszcze': form.cleaned_data['tluszcze']
            })
            if not created:
                produkt.kalorie = form.cleaned_data['kalorie']
                produkt.bialko = form.cleaned_data['bialko']
                produkt.weglowodany = form.cleaned_data['weglowodany']
                produkt.tluszcze = form.cleaned_data['tluszcze']
                produkt.save()
            return redirect('index')
    else:
        form = ProduktForm()
    return render(request, 'produkty/dodaj_produkt.html', {'form': form})


def edytuj_produkt(request, produkt_id):
    produkt = get_object_or_404(Produkt, id=produkt_id)
    if request.method == 'POST':
        form = ProduktForm(request.POST, instance=produkt)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = ProduktForm(instance=produkt)
    return render(request, 'produkty/edytuj_produkt.html', {'form': form})


def dodaj_konsumpcje(request):
    if request.method == 'POST':
        form = KonsumpcjaForm(request.POST)
        if form.is_valid():
            dzien, created = Dzien.objects.get_or_create(data=datetime.date.today(), user=request.user)
            podziel_na = form.cleaned_data['podziel_na']
            ilosc_gramow = form.cleaned_data['ilosc_gramow'] / podziel_na
            Konsumpcja.objects.create(
                produkt=form.cleaned_data['produkt'],
                dzien=dzien,
                user=request.user,
                ilosc_gramow=ilosc_gramow
            )
            return redirect('dodaj_konsumpcje')
    else:
        form = KonsumpcjaForm()
        wyszukiwane_slowo = request.GET.get('wyszukiwane_slowo')
        if wyszukiwane_slowo:
            produkty = Produkt.objects.filter(nazwa__icontains=wyszukiwane_slowo)
            form.fields['produkt'].queryset = produkty

    dodane_konsumpcje = Konsumpcja.objects.filter(dzien__data=datetime.date.today(), user=request.user)  # Pobierz wszystkie dodane konsumpcje

    return render(request, 'produkty/dodaj_konsumpcje.html', {'form': form, 'dodane_konsumpcje': dodane_konsumpcje})


def usun_konsumpcje(request, konsumpcja_id):
    konsumpcja = get_object_or_404(Konsumpcja, id=konsumpcja_id)
    if request.method == 'POST':
        konsumpcja.delete()
        return redirect('index')
    return render(request, 'produkty/usun_konsumpcje.html', {'konsumpcja': konsumpcja})


def edytuj_konsumpcje(request, konsumpcja_id):
    konsumpcja = get_object_or_404(Konsumpcja, id=konsumpcja_id)
    if request.method == 'POST':
        form = KonsumpcjaForm(request.POST, instance=konsumpcja)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = KonsumpcjaForm(instance=konsumpcja)
    return render(request, 'produkty/edytuj_konsumpcje.html', {'form': form})


def dodaj_konsumpcje(request):
    if request.method == 'POST':
        form = KonsumpcjaForm(request.POST)
        if form.is_valid():
            dzien, created = Dzien.objects.get_or_create(data=datetime.date.today(), user=request.user)
            podziel_na = form.cleaned_data['podziel_na']
            ilosc_gramow = form.cleaned_data['ilosc_gramow'] / podziel_na
            produkt = form.cleaned_data['produkt']
            Konsumpcja.objects.create(
                produkt=produkt,
                dzien=dzien,
                user=request.user,
                ilosc_gramow=ilosc_gramow,
                kalorie=produkt.kalorie * ilosc_gramow / 100,
                bialko=produkt.bialko * ilosc_gramow / 100,
                weglowodany=produkt.weglowodany * ilosc_gramow / 100,
                tluszcze=produkt.tluszcze * ilosc_gramow / 100
            )
            return redirect('dodaj_konsumpcje')
    else:
        form = KonsumpcjaForm()
        wyszukiwane_slowo = request.GET.get('wyszukiwane_slowo')
        if wyszukiwane_slowo:
            produkty = Produkt.objects.filter(nazwa__icontains=wyszukiwane_slowo)
            form.fields['produkt'].queryset = produkty
    return render(request, 'produkty/dodaj_konsumpcje.html', {'form': form})


def wykres(request):
    dzien = Dzien.objects.filter(data=datetime.date.today(), user=request.user).first()
    if dzien:
        konsumpcje = dzien.konsumpcja_set.all()
        labels = [k.produkt.nazwa for k in konsumpcje]
        kalorie = [k.kalorie for k in konsumpcje]
        bialko = [k.bialko for k in konsumpcje]
        weglowodany = [k.weglowodany for k in konsumpcje]
        tluszcze = [k.tluszcze for k in konsumpcje]
    else:
        labels = []
        kalorie = []
        bialko = []
        weglowodany = []
        tluszcze = []

    return render(request, 'produkty/wykres.html', {
        'labels': labels,
        'kalorie': kalorie,
        'bialko': bialko,
        'weglowodany': weglowodany,
        'tluszcze': tluszcze,
    })


def test_view(request):
    user_language = 'sv'  # Zmień na język, który chcesz przetestować
    translation.activate(user_language)
    response = render(request, 'produkty/index.html')
    response.set_cookie(settings.LANGUAGE_COOKIE_NAME, user_language)
    return response


@login_required
def index(request):
    dzien = Dzien.objects.filter(data=datetime.date.today(), user=request.user).first()
    if dzien:
        konsumpcje = dzien.konsumpcja_set.all()
        total_kalorie = sum(k.kalorie_obliczone for k in konsumpcje)
        total_bialko = sum(k.bialko_obliczone for k in konsumpcje)
        total_weglowodany = sum(k.weglowodany_obliczone for k in konsumpcje)
        total_tluszcze = sum(k.tluszcze_obliczone for k in konsumpcje)

        # Przykładowy limit kalorii
        limit_kalorii = Dzien.maks_kalorie_dzien
        przekroczone_dzien = total_kalorie > limit_kalorii
    else:
        konsumpcje = []
        total_kalorie = 0
        total_bialko = 0
        total_weglowodany = 0
        total_tluszcze = 0
        tygodniowe_kalorie = 0
        miesieczne_kalorie = 0
        przekroczone_dzien = 0

    return render(request, 'produkty/index.html', {
        'dzien': dzien,
        'konsumpcje': konsumpcje,
        'total_kalorie': total_kalorie,
        'total_bialko': total_bialko,
        'total_weglowodany': total_weglowodany,
        'total_tluszcze': total_tluszcze,
        'przekroczone_dzien': przekroczone_dzien,
    })