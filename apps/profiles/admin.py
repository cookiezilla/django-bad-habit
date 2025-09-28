from django.contrib import admin
from .models import UserAccount, UserProfile

# Register your models here.

class UserAccountAdmin(admin.ModelAdmin):
    pass

class UserProfileAdmin(admin.ModelAdmin):
    pass

admin.site.register(UserAccount, UserAccountAdmin)
admin.site.register(UserProfile, UserProfileAdmin)