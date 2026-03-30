from django.contrib import admin

# Register your models here.
from django.contrib import admin
# استيراد الجداول (الموديلات) من ملف models.py الموجود في نفس المجلد
from .models import Category, Customer, Project, Installment, Task

# تسجيل الجداول لتظهر في لوحة التحكم (Django Admin)
admin.site.register(Category)
admin.site.register(Customer)
admin.site.register(Project)
admin.site.register(Installment)
admin.site.register(Task)