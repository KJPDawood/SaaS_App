# Generated migration for report_management models

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='Report',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('report_type', models.CharField(choices=[('sales', 'Sales Report'), ('purchases', 'Purchase Report'), ('payments', 'Payment Report'), ('monthly_sales', 'Monthly Sales Report'), ('monthly_purchases', 'Monthly Purchases Report'), ('top_items', 'Top Selling Items'), ('vendor_performance', 'Vendor Performance'), ('client_purchases', 'Client Purchases'), ('inventory', 'Inventory Report'), ('profit_loss', 'Profit & Loss Report')], max_length=50)),
                ('title', models.CharField(max_length=255)),
                ('description', models.TextField(blank=True)),
                ('data', models.JSONField(help_text='Cached report data in JSON format')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('date_from', models.DateTimeField(blank=True, null=True)),
                ('date_to', models.DateTimeField(blank=True, null=True)),
                ('generated_in_ms', models.IntegerField(blank=True, help_text='Time taken to generate report in milliseconds', null=True)),
                ('created_by', models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='reports_created', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'ordering': ['-created_at'],
            },
        ),
        migrations.CreateModel(
            name='Dashboard',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(default='My Dashboard', max_length=255)),
                ('description', models.TextField(blank=True)),
                ('layout', models.CharField(choices=[('grid', 'Grid (3 columns)'), ('wide', 'Wide (2 columns)'), ('single', 'Single Column')], default='grid', max_length=20)),
                ('is_public', models.BooleanField(default=False, help_text='Share dashboard with other users')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('user', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='dashboard', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'verbose_name_plural': 'Dashboards',
            },
        ),
        migrations.CreateModel(
            name='ReportSchedule',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('report_type', models.CharField(choices=[('sales', 'Sales Report'), ('purchases', 'Purchase Report'), ('payments', 'Payment Report'), ('monthly_sales', 'Monthly Sales Report'), ('monthly_purchases', 'Monthly Purchases Report'), ('top_items', 'Top Selling Items'), ('vendor_performance', 'Vendor Performance'), ('client_purchases', 'Client Purchases'), ('inventory', 'Inventory Report'), ('profit_loss', 'Profit & Loss Report')], max_length=50)),
                ('frequency', models.CharField(choices=[('daily', 'Daily'), ('weekly', 'Weekly'), ('monthly', 'Monthly')], max_length=20)),
                ('day_of_week', models.IntegerField(blank=True, choices=[(0, 'Monday'), (1, 'Tuesday'), (2, 'Wednesday'), (3, 'Thursday'), (4, 'Friday'), (5, 'Saturday'), (6, 'Sunday')], null=True)),
                ('day_of_month', models.IntegerField(blank=True, help_text='Day of month (1-31)', null=True)),
                ('time', models.TimeField(default='08:00:00')),
                ('recipient_emails', models.TextField(help_text='Comma-separated email addresses to send report to')),
                ('is_active', models.BooleanField(default=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('last_run', models.DateTimeField(blank=True, null=True)),
                ('next_run', models.DateTimeField(blank=True, null=True)),
                ('created_by', models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='report_schedules', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'ordering': ['report_type', 'frequency'],
            },
        ),
        migrations.CreateModel(
            name='ReportMetadata',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('query_count', models.IntegerField(default=0, help_text='Number of database queries')),
                ('total_records', models.IntegerField(default=0, help_text='Total records processed')),
                ('view_count', models.IntegerField(default=0)),
                ('last_viewed_at', models.DateTimeField(blank=True, null=True)),
                ('is_cached', models.BooleanField(default=True)),
                ('cache_expires_at', models.DateTimeField(blank=True, null=True)),
                ('last_viewed_by', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL)),
                ('report', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='metadata', to='report_management.report')),
            ],
            options={
                'verbose_name_plural': 'Report Metadata',
            },
        ),
        migrations.CreateModel(
            name='DashboardWidget',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('widget_type', models.CharField(choices=[('total_sales', 'Total Sales'), ('total_purchases', 'Total Purchases'), ('total_payments', 'Total Payments'), ('monthly_sales', 'Monthly Sales'), ('top_items', 'Top Selling Items'), ('vendor_performance', 'Vendor Performance'), ('inventory_status', 'Inventory Status'), ('profit_loss', 'Profit & Loss'), ('payment_status', 'Payment Status'), ('client_summary', 'Client Summary'), ('vendor_summary', 'Vendor Summary')], max_length=50)),
                ('title', models.CharField(max_length=255)),
                ('size', models.CharField(choices=[('small', 'Small (1x1)'), ('medium', 'Medium (2x1)'), ('large', 'Large (2x2)')], default='medium', max_length=20)),
                ('position', models.IntegerField(default=0, help_text='Display order')),
                ('is_visible', models.BooleanField(default=True)),
                ('refresh_interval', models.IntegerField(default=300, help_text='Refresh interval in seconds')),
                ('settings', models.JSONField(blank=True, default=dict)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('dashboard', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='widgets', to='report_management.dashboard')),
            ],
            options={
                'ordering': ['dashboard', 'position'],
            },
        ),
        migrations.AddIndex(
            model_name='report',
            index=models.Index(fields=['report_type', '-created_at'], name='report_mana_report__idx'),
        ),
        migrations.AddIndex(
            model_name='report',
            index=models.Index(fields=['created_by', '-created_at'], name='report_mana_created_idx'),
        ),
        migrations.AddIndex(
            model_name='dashboardwidget',
            index=models.Index(fields=['dashboard', 'position'], name='report_mana_dashboa_idx'),
        ),
    ]
