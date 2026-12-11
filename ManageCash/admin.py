from django.contrib import admin

# Register your models here.
from .models import AddCash, Expense

admin.site.register(AddCash)
admin.site.register(Expense)
