from django.contrib import admin
from .models import Student, House, Telecom, Titanic, Diabetes, Avocado, Mushrooms, Bank

admin.site.register(Student)
admin.site.register(House)
admin.site.register(Titanic)
admin.site.register(Bank)
admin.site.register(Telecom)
admin.site.register(Diabetes)
admin.site.register(Avocado)
admin.site.register(Mushrooms)