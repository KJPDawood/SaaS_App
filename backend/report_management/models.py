from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone

User = get_user_model()

class Report(models.Model):
    """
    Model to store generated reports with caching.
    Allows admins to generate and store reports for later reference.
    """
    REPORT_TYPE_CHOICES = (
        ('sales', 'Sales Report'),
        ('purchases', 'Purchase Report'),
        ('payments', 'Payment Report'),
        ('monthly_sales', 'Monthly Sales Report'),
        ('monthly_purchases', 'Monthly Purchases Report'),
        ('top_items', 'Top Selling Items'),
        ('vendor_performance', 'Vendor Performance'),
        ('client_purchases', 'Client Purchases'),
        ('inventory', 'Inventory Report'),
        ('profit_loss', 'Profit & Loss Report'),
    )
    
    report_type = models.CharField(max_length=50, choices=REPORT_TYPE_CHOICES)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    data = models.JSONField(help_text="Cached report data in JSON format")
    
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='reports_created')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Date range for filtering
    date_from = models.DateTimeField(null=True, blank=True)
    date_to = models.DateTimeField(null=True, blank=True)
    
    # Performance tracking
    generated_in_ms = models.IntegerField(null=True, blank=True, help_text="Time taken to generate report in milliseconds")
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['report_type', '-created_at']),
            models.Index(fields=['created_by', '-created_at']),
        ]
    
    def __str__(self):
        return f"{self.title} - {self.created_at.strftime('%Y-%m-%d')}"


class ReportSchedule(models.Model):
    """
    Model to schedule automatic report generation.
    Supports daily, weekly, and monthly schedules.
    """
    FREQUENCY_CHOICES = (
        ('daily', 'Daily'),
        ('weekly', 'Weekly'),
        ('monthly', 'Monthly'),
    )
    
    DAY_OF_WEEK_CHOICES = (
        (0, 'Monday'),
        (1, 'Tuesday'),
        (2, 'Wednesday'),
        (3, 'Thursday'),
        (4, 'Friday'),
        (5, 'Saturday'),
        (6, 'Sunday'),
    )
    
    report_type = models.CharField(max_length=50, choices=Report.REPORT_TYPE_CHOICES)
    frequency = models.CharField(max_length=20, choices=FREQUENCY_CHOICES)
    
    # For weekly schedules
    day_of_week = models.IntegerField(choices=DAY_OF_WEEK_CHOICES, null=True, blank=True)
    
    # For monthly schedules (1-31)
    day_of_month = models.IntegerField(null=True, blank=True, help_text="Day of month (1-31)")
    
    # Time of day to generate report (HH:MM)
    time = models.TimeField(default='08:00:00')
    
    # Recipients
    recipient_emails = models.TextField(help_text="Comma-separated email addresses to send report to")
    
    is_active = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='report_schedules')
    created_at = models.DateTimeField(auto_now_add=True)
    last_run = models.DateTimeField(null=True, blank=True)
    next_run = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['report_type', 'frequency']
    
    def __str__(self):
        return f"{self.get_report_type_display()} - {self.get_frequency_display()}"
    
    def get_recipient_emails(self):
        """Split comma-separated emails into a list"""
        return [email.strip() for email in self.recipient_emails.split(',') if email.strip()]


class Dashboard(models.Model):
    """
    Model for customizable user dashboards.
    Users can create and customize their dashboard layouts.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='dashboard')
    title = models.CharField(max_length=255, default='My Dashboard')
    description = models.TextField(blank=True)
    
    # Layout preferences
    layout = models.CharField(
        max_length=20,
        choices=[
            ('grid', 'Grid (3 columns)'),
            ('wide', 'Wide (2 columns)'),
            ('single', 'Single Column'),
        ],
        default='grid'
    )
    
    is_public = models.BooleanField(default=False, help_text="Share dashboard with other users")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = "Dashboards"
    
    def __str__(self):
        return f"{self.user.username}'s Dashboard"


class DashboardWidget(models.Model):
    """
    Model for individual dashboard widgets.
    Each dashboard can have multiple widgets showing different metrics.
    """
    WIDGET_TYPE_CHOICES = (
        ('total_sales', 'Total Sales'),
        ('total_purchases', 'Total Purchases'),
        ('total_payments', 'Total Payments'),
        ('monthly_sales', 'Monthly Sales'),
        ('top_items', 'Top Selling Items'),
        ('vendor_performance', 'Vendor Performance'),
        ('inventory_status', 'Inventory Status'),
        ('profit_loss', 'Profit & Loss'),
        ('payment_status', 'Payment Status'),
        ('client_summary', 'Client Summary'),
        ('vendor_summary', 'Vendor Summary'),
    )
    
    SIZE_CHOICES = (
        ('small', 'Small (1x1)'),
        ('medium', 'Medium (2x1)'),
        ('large', 'Large (2x2)'),
    )
    
    dashboard = models.ForeignKey(Dashboard, on_delete=models.CASCADE, related_name='widgets')
    widget_type = models.CharField(max_length=50, choices=WIDGET_TYPE_CHOICES)
    title = models.CharField(max_length=255)
    
    # Display settings
    size = models.CharField(max_length=20, choices=SIZE_CHOICES, default='medium')
    position = models.IntegerField(default=0, help_text="Display order")
    
    # Data preferences
    is_visible = models.BooleanField(default=True)
    refresh_interval = models.IntegerField(default=300, help_text="Refresh interval in seconds")
    
    # Custom settings (stored as JSON for flexibility)
    settings = models.JSONField(default=dict, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['dashboard', 'position']
        indexes = [
            models.Index(fields=['dashboard', 'position']),
        ]
    
    def __str__(self):
        return f"{self.title} - {self.dashboard.user.username}"


class ReportMetadata(models.Model):
    """
    Model to track metadata about reports.
    Helps with analytics and optimization.
    """
    report = models.OneToOneField(Report, on_delete=models.CASCADE, related_name='metadata')
    
    # Performance metrics
    query_count = models.IntegerField(default=0, help_text="Number of database queries")
    total_records = models.IntegerField(default=0, help_text="Total records processed")
    
    # Access tracking
    view_count = models.IntegerField(default=0)
    last_viewed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    last_viewed_at = models.DateTimeField(null=True, blank=True)
    
    # Status
    is_cached = models.BooleanField(default=True)
    cache_expires_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        verbose_name_plural = "Report Metadata"
    
    def __str__(self):
        return f"Metadata for {self.report.title}"
    
    def increment_view_count(self, user):
        """Increment view count and update last viewed info"""
        self.view_count += 1
        self.last_viewed_by = user
        self.last_viewed_at = timezone.now()
        self.save()
