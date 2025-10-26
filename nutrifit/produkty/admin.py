from django.contrib import admin

# Register your models here.
from .models import Produkt,Dzien,Konsumpcja,TygodnioweZapotrzebowanie

admin.site.register(Produkt)
admin.site.register(Dzien)
admin.site.register(Konsumpcja)
admin.site.register(TygodnioweZapotrzebowanie)