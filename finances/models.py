from django.db import models
from django.utils import timezone


class Category(models.Model):
    """Catégorie de transaction (Dîme, Offrande, Offrande locale, Sorties, etc.)"""
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Transaction(models.Model):
    """Transaction financière (entrée ou sortie)"""
    TRANSACTION_TYPES = [
        ('income', 'Entrée'),
        ('expense', 'Sortie'),
    ]

    transaction_type = models.CharField(max_length=10, choices=TRANSACTION_TYPES)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='transactions')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField(default=timezone.now)
    description = models.TextField(blank=True)
    donor_name = models.CharField(max_length=200, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.get_transaction_type_display()} - {self.category.name} - {self.amount}"


class Report(models.Model):
    """Rapport généré"""
    report_type = models.CharField(max_length=50)
    start_date = models.DateField()
    end_date = models.DateField()
    generated_at = models.DateTimeField(auto_now_add=True)
    pdf_file = models.FileField(upload_to='reports/', blank=True, null=True)

    def __str__(self):
        return f"{self.report_type} - {self.start_date} to {self.end_date}"
