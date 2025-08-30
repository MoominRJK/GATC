from django.contrib import admin

from .models import Item, WantToGoItem, WantToGo, UserProfile, Press

admin.site.register(Item)
admin.site.register(WantToGoItem)
admin.site.register(WantToGo)
admin.site.register(UserProfile)
admin.site.register(Press)
