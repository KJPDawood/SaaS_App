from django.contrib import admin
from .models import Report, ReportSchedule, Dashboard, DashboardWidget, ReportMetadata


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ('title', 'report_type', 'created_by', 'created_at', 'generated_in_ms')
    list_filter = ('report_type', 'created_at')
    search_fields = ('title', 'description')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Report Information', {
            'fields': ('report_type', 'title', 'description')
        }),
        ('Data', {
            'fields': ('data',)
        }),
        ('Date Range', {
            'fields': ('date_from', 'date_to'),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_by', 'created_at', 'updated_at', 'generated_in_ms'),
            'classes': ('collapse',)
        }),
    )


@admin.register(ReportSchedule)
class ReportScheduleAdmin(admin.ModelAdmin):
    list_display = ('report_type', 'frequency', 'time', 'is_active', 'last_run', 'next_run')
    list_filter = ('report_type', 'frequency', 'is_active', 'created_at')
    search_fields = ('recipient_emails',)
    readonly_fields = ('created_at', 'last_run', 'next_run')
    fieldsets = (
        ('Report Schedule', {
            'fields': ('report_type', 'frequency')
        }),
        ('Schedule Details', {
            'fields': ('day_of_week', 'day_of_month', 'time')
        }),
        ('Recipients', {
            'fields': ('recipient_emails',),
            'description': 'Enter comma-separated email addresses'
        }),
        ('Status', {
            'fields': ('is_active', 'created_by', 'created_at', 'last_run', 'next_run'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Dashboard)
class DashboardAdmin(admin.ModelAdmin):
    list_display = ('user', 'title', 'layout', 'is_public', 'updated_at')
    list_filter = ('layout', 'is_public', 'created_at')
    search_fields = ('title', 'user__username')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Dashboard', {
            'fields': ('user', 'title', 'description')
        }),
        ('Display Settings', {
            'fields': ('layout', 'is_public')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


class DashboardWidgetInline(admin.TabularInline):
    model = DashboardWidget
    extra = 1
    fields = ('widget_type', 'title', 'size', 'position', 'is_visible', 'refresh_interval')


@admin.register(DashboardWidget)
class DashboardWidgetAdmin(admin.ModelAdmin):
    list_display = ('title', 'widget_type', 'dashboard', 'size', 'position', 'is_visible')
    list_filter = ('widget_type', 'size', 'is_visible', 'dashboard__user')
    search_fields = ('title', 'dashboard__title')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Widget Information', {
            'fields': ('dashboard', 'widget_type', 'title')
        }),
        ('Display Settings', {
            'fields': ('size', 'position', 'is_visible', 'refresh_interval')
        }),
        ('Custom Settings', {
            'fields': ('settings',),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(ReportMetadata)
class ReportMetadataAdmin(admin.ModelAdmin):
    list_display = ('report', 'view_count', 'is_cached', 'last_viewed_at')
    list_filter = ('is_cached', 'view_count', 'last_viewed_at')
    search_fields = ('report__title',)
    readonly_fields = ('view_count', 'last_viewed_by', 'last_viewed_at')
    fieldsets = (
        ('Report', {
            'fields': ('report',)
        }),
        ('Performance', {
            'fields': ('query_count', 'total_records')
        }),
        ('Access Tracking', {
            'fields': ('view_count', 'last_viewed_by', 'last_viewed_at'),
            'classes': ('collapse',)
        }),
        ('Cache', {
            'fields': ('is_cached', 'cache_expires_at'),
            'classes': ('collapse',)
        }),
    )
