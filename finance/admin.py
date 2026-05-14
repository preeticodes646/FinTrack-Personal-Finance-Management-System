from django.contrib import admin
from import_export import resources
from import_export.admin import ExportMixin
from .models import Transaction, Goal


# Resource class for import/export
class TransactionResource(resources.ModelResource):
    class Meta:
        model = Transaction
        fields = ('date', 'title', 'amount', 'transaction_type')


# Admin configuration
class TransactionAdmin(ExportMixin, admin.ModelAdmin):
    resource_class = TransactionResource
    list_display = ('date', 'title', 'amount', 'transaction_type')
    search_fields = ('title',)


# Register models
admin.site.register(Transaction, TransactionAdmin)
admin.site.register(Goal)