from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.db.models import Sum
from django.utils import timezone
from datetime import timedelta
from weasyprint import HTML
from .models import Category, Transaction


def dashboard(request):
    """Tableau de bord principal"""
    # Récupérer les catégories principales
    categories = Category.objects.all()
    
    # Transactions récentes
    recent_transactions = Transaction.objects.order_by('-date')[:10]
    
    # Totaux par type de transaction
    total_income = Transaction.objects.filter(transaction_type='income').aggregate(Sum('amount'))['amount__sum'] or 0
    total_expense = Transaction.objects.filter(transaction_type='expense').aggregate(Sum('amount'))['amount__sum'] or 0
    
    context = {
        'categories': categories,
        'recent_transactions': recent_transactions,
        'total_income': total_income,
        'total_expense': total_expense,
        'balance': total_income - total_expense,
    }
    return render(request, 'finances/dashboard.html', context)


def generate_report(request, report_type='all'):
    """Générer un rapport financier"""
    # Récupérer les dates depuis les paramètres ou utiliser le mois en cours
    start_date_str = request.GET.get('start_date')
    end_date_str = request.GET.get('end_date')
    
    if start_date_str and end_date_str:
        from datetime import datetime
        start_date = datetime.strptime(start_date_str, '%Y-%m-%d').date()
        end_date = datetime.strptime(end_date_str, '%Y-%m-%d').date()
    else:
        # Par défaut: mois en cours
        today = timezone.now().date()
        start_date = today.replace(day=1)
        end_date = today
    
    # Filtrer les transactions par période
    transactions = Transaction.objects.filter(date__range=[start_date, end_date])
    
    # Filtrer par type de rapport si spécifié
    if report_type == 'tithe':
        category = get_object_or_404(Category, name__icontains='dîme')
        transactions = transactions.filter(category=category, transaction_type='income')
    elif report_type == 'offering':
        category = get_object_or_404(Category, name__icontains='offrande')
        transactions = transactions.filter(category=category, transaction_type='income')
    elif report_type == 'local_offering':
        category = get_object_or_404(Category, name__icontains='offrande locale')
        transactions = transactions.filter(category=category, transaction_type='income')
    elif report_type == 'expenses':
        transactions = transactions.filter(transaction_type='expense')
    
    # Calculer les totaux par catégorie
    categories_summary = []
    for category in Category.objects.all():
        cat_transactions = transactions.filter(category=category)
        total = cat_transactions.aggregate(Sum('amount'))['amount__sum'] or 0
        if total > 0:
            categories_summary.append({
                'category': category,
                'total': total,
                'count': cat_transactions.count()
            })
    
    # Totaux globaux
    total_income = transactions.filter(transaction_type='income').aggregate(Sum('amount'))['amount__sum'] or 0
    total_expense = transactions.filter(transaction_type='expense').aggregate(Sum('amount'))['amount__sum'] or 0
    
    context = {
        'transactions': transactions,
        'categories_summary': categories_summary,
        'start_date': start_date,
        'end_date': end_date,
        'total_income': total_income,
        'total_expense': total_expense,
        'report_type': report_type,
        'generated_at': timezone.now(),
    }
    
    # Vérifier si on veut exporter en PDF
    if request.GET.get('format') == 'pdf':
        return generate_pdf_report(context)
    
    return render(request, 'finances/report.html', context)


def generate_pdf_report(context):
    """Générer un rapport PDF"""
    html_content = render_to_string_pdf('finances/report_pdf.html', context)
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="rapport_financier_{context["start_date"]}_{context["end_date"]}.pdf"'
    
    HTML(string=html_content).write_pdf(response)
    return response


def render_to_string_pdf(template_name, context):
    """Rendu de template pour PDF"""
    from django.template.loader import render_to_string
    return render_to_string(template_name, context)


def add_transaction(request):
    """Ajouter une nouvelle transaction"""
    from django import forms
    from django.shortcuts import redirect
    
    class TransactionForm(forms.ModelForm):
        class Meta:
            model = Transaction
            fields = ['transaction_type', 'category', 'amount', 'date', 'description', 'donor_name']
            widgets = {
                'date': forms.DateInput(attrs={'type': 'date'}),
            }
    
    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = TransactionForm()
    
    return render(request, 'finances/add_transaction.html', {'form': form})
