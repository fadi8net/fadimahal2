from django.db import models
from django.core.validators import MinValueValidator
from django.utils import timezone
from decimal import Decimal


class Installation(models.Model):
    installation_site = models.CharField(max_length=200, verbose_name="موقع التركيب")
    installation_date = models.DateField(default=timezone.now, verbose_name="تاريخ التركيب")
    price_offer = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="عرض السعر")
    purchase_invoice_number = models.CharField(max_length=50, verbose_name="رقم فاتورة الشراء")
    purchase_invoice_file = models.FileField(upload_to='purchase_invoices/', verbose_name="ملف فاتورة الشراء")
    total_purchase_invoice = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        validators=[MinValueValidator(Decimal('0'))],
        verbose_name="إجمالي فاتورة الشراء"
    )
    total_paid = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        validators=[MinValueValidator(Decimal('0'))],
        verbose_name="إجمالي المدفوع"
    )
    organization_invoice_file = models.FileField(
        upload_to='organization_invoices/', 
        verbose_name="ملف فاتورة المؤسسة",
        blank=True,
        null=True
    )
    installation_cost = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        validators=[MinValueValidator(Decimal('0'))],
        verbose_name="حساب التركيب"
    )
    technician_name = models.CharField(max_length=100, verbose_name="اسم الفني")
    discount = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        editable=False,
        default=Decimal('0'),
        verbose_name="الخصم (10%)"
    )
    net_amount = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        editable=False,
        default=Decimal('0'),
        verbose_name="الصافي"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def calculate_discount_and_net(self):
        # حساب الخصم والصافي باستخدام Decimal فقط
        profit = self.total_paid - self.total_purchase_invoice - self.installation_cost
        self.discount = (profit * Decimal('10')) / Decimal('100')  # طريقة آمنة لحساب 10%
        self.net_amount = profit - self.discount
        return self.net_amount

    def save(self, *args, **kwargs):
        self.calculate_discount_and_net()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.installation_site} - {self.installation_date}"

    class Meta:
        verbose_name = "تركيب"
        verbose_name_plural = "التركيبات"
        ordering = ['-installation_date']