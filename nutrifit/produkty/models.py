# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class Produkt(models.Model):
    nazwa = models.CharField(max_length=100)
    kalorie = models.IntegerField()
    bialko = models.FloatField()
    weglowodany = models.FloatField()
    tluszcze = models.FloatField()

    def __str__(self):
        return f'{self.nazwa}'


class Dzien(models.Model):
    data = models.DateField()
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    maks_kalorie_dzien =2400

    def __str__(self):
        return f'{self.data}'


class Konsumpcja(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, default=1)
    produkt = models.ForeignKey(Produkt, on_delete=models.CASCADE)
    dzien = models.ForeignKey(Dzien, on_delete=models.CASCADE)
    ilosc_gramow = models.FloatField()
    kalorie = models.FloatField(default=0)
    bialko = models.FloatField(default=0)
    weglowodany = models.FloatField( default=0)
    tluszcze = models.FloatField( default=0)

    @property
    def kalorie_obliczone(self):
        return self.kalorie or (self.produkt.kalorie * self.ilosc_gramow / 100)

    @property
    def bialko_obliczone(self):
        return self.bialko or (self.produkt.bialko * self.ilosc_gramow / 100)

    @property
    def weglowodany_obliczone(self):
        return self.weglowodany or (self.produkt.weglowodany * self.ilosc_gramow / 100)

    @property
    def tluszcze_obliczone(self):
        return self.tluszcze or (self.produkt.tluszcze * self.ilosc_gramow / 100)
    
    def __str__(self):
        return f'{self.produkt}'


class TygodnioweZapotrzebowanie(models.Model):
    tydzien = models.DateField()
    maks_kalorie = models.IntegerField(default=2400)

    def __str__(self):
        return f'{self.tydzien}'
