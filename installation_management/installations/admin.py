from django.contrib import admin
from .models import Installation
from django.utils.html import format_html

class InstallationAdmin(admin.ModelAdmin):
    list_display = (
        'installation_site',
        'installation_date',
        'technician_name',
        'total_purchase_invoice',
        'total_paid',
        'installation_cost',
        'discount',
        'net_amount',
        'net_amount_formatted',
        'purchase_invoice_link',
        'organization_invoice_link',
    )
    list_filter = ('installation_date', 'technician_name')
    search_fields = ('installation_site', 'purchase_invoice_number', 'technician_name')
    date_hierarchy = 'installation_date'
    ordering = ('-installation_date',)

    def purchase_invoice_link(self, obj):
        if obj.purchase_invoice_file:
            return format_html('<a href="{0}" target="_blank">عرض الفاتورة</a>', obj.purchase_invoice_file.url)
        return "-"
    purchase_invoice_link.short_description = "فاتورة الشراء"

    def organization_invoice_link(self, obj):
        if obj.organization_invoice_file:
            return format_html('<a href="{0}" target="_blank">عرض الفاتورة</a>', obj.organization_invoice_file.url)
        return "-"
    organization_invoice_link.short_description = "فاتورة المؤسسة"

    def net_amount_formatted(self, obj):
        return f"﷼ {obj.net_amount:,.2f}"
    net_amount_formatted.short_description = "الصافي"

    readonly_fields = ('discount', 'net_amount')

admin.site.register(Installation, InstallationAdmin)