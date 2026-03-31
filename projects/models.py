from django.db import models
from django.conf import settings
# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=255)
    def __str__(self):
        return self.name

class Customer(models.Model):
    name = models.CharField(max_length=255, verbose_name="اسم العميل")
    phone = models.CharField(max_length=20, verbose_name="رقم التواصل")
    address = models.TextField(blank=True, null=True, verbose_name="العنوان")

    def __str__(self):
        return self.name

class ProjectStatus(models.IntegerChoices):
    PENDING = 1, 'Pending'
    COMPLETED = 2, 'completed'
    POSTPONED = 3, 'postponed'
    CANCELED = 4, 'canceled'



class Project(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    status = models.IntegerField(
        choices=ProjectStatus.choices,
        default=ProjectStatus.PENDING
    )
    customer = models.ForeignKey(
        Customer,
        on_delete=models.PROTECT,
        verbose_name="العميل",
        null=True

    )
    total_value = models.DecimalField(max_digits=12, decimal_places=2, default=0, verbose_name="إجمالي قيمة المشروع")
    contract_date = models.DateField(null=True, blank=True, verbose_name="تاريخ العقد")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True

    )


    def __str__(self):
        return self.title

class Installment(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='installments')
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="مبلغ القسط")
    due_date = models.DateField(verbose_name="تاريخ الاستحقاق")
    is_paid = models.BooleanField(default=False, verbose_name="هل تم الدفع؟")

    def __str__(self):
        return f"قسط بقيمة {self.amount} لمشروع {self.project.title}"

class Task(models.Model):
    description = models.TextField()
    is_completed = models.BooleanField(default=False)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)

    def __str__(self):
        return self.description