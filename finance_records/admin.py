from django.contrib import admin
from .models import Role, FinancialRecord


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name', 'description']
    ordering = ['name']


@admin.register(FinancialRecord)
class FinancialRecordAdmin(admin.ModelAdmin):
    list_display = ['user', 'amount', 'record_type', 'category', 'date', 'is_deleted', 'created_at']
    list_filter = ['record_type', 'category', 'date', 'is_deleted', 'created_at']
    search_fields = ['user__username', 'description', 'category']
    readonly_fields = ['id', 'created_at', 'updated_at']
    ordering = ['-date', '-created_at']

    fieldsets = (
        ('Basic Information', {
            'fields': ('id', 'user', 'amount', 'record_type', 'category')
        }),
        ('Details', {
            'fields': ('description', 'date')
        }),
        ('Status', {
            'fields': ('is_deleted',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def get_queryset(self, request):
        return FinancialRecord.objects.all()