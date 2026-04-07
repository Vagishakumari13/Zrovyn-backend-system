from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone
import uuid

from users.models import CustomUser   

class Role(models.Model):
    ROLE_CHOICES = [
        ('viewer', 'Viewer'),
        ('analyst', 'Analyst'),
        ('admin', 'Admin'),
    ]

    name = models.CharField(max_length=50, choices=ROLE_CHOICES, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.get_name_display()


class FinancialRecord(models.Model):
    RECORD_TYPE_CHOICES = [
        ('income', 'Income'),
        ('expense', 'Expense'),
    ]

    CATEGORY_CHOICES = [
        ('salary', 'Salary'),
        ('bonus', 'Bonus'),
        ('investment', 'Investment'),
        ('food', 'Food'),
        ('transport', 'Transport'),
        ('utilities', 'Utilities'),
        ('entertainment', 'Entertainment'),
        ('healthcare', 'Healthcare'),
        ('education', 'Education'),
        ('other', 'Other'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    
    user = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        related_name='financial_records'
    )

    amount = models.DecimalField(max_digits=15, decimal_places=2)
    record_type = models.CharField(max_length=20, choices=RECORD_TYPE_CHOICES)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    description = models.TextField(blank=True, null=True)
    date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_deleted = models.BooleanField(default=False)

    class Meta:
        ordering = ['-date', '-created_at']

    def __str__(self):
        return f"{self.get_record_type_display()}: {self.amount} on {self.date}"

    def clean(self):
        if self.amount <= 0:
            raise ValidationError('Amount must be greater than 0.')
        if self.date > timezone.now().date():
            raise ValidationError('Date cannot be in the future.')

    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)