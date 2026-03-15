from django.contrib import admin
from .models import Customer, Contact, Lead, FollowUp

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'status', 'created_at')
    list_filter = ('status',)

admin.site.register(Contact)
admin.site.register(Lead)
admin.site.register(FollowUp)
