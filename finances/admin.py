from django.contrib import admin
from .models import Category, Transaction, Report

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ['transaction_type', 'category', 'amount', 'date', 'donor_name']
    list_filter = ['transaction_type', 'category', 'date']
    search_fields = ['donor_name', 'description']
    date_hierarchy = 'date'

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ['report_type', 'start_date', 'end_date', 'generated_at']
    list_filter = ['report_type', 'generated_at']
