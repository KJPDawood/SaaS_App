from rest_framework import serializers
from .models import Report, ReportSchedule, Dashboard, DashboardWidget, ReportMetadata


class ReportSerializer(serializers.ModelSerializer):
    created_by_username = serializers.CharField(source='created_by.username', read_only=True)
    
    class Meta:
        model = Report
        fields = [
            'id', 'report_type', 'title', 'description', 'data',
            'created_by', 'created_by_username', 'created_at', 'updated_at',
            'date_from', 'date_to', 'generated_in_ms'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'created_by']


class ReportListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for listing reports"""
    created_by_username = serializers.CharField(source='created_by.username', read_only=True)
    
    class Meta:
        model = Report
        fields = [
            'id', 'report_type', 'title', 'created_by_username',
            'created_at', 'generated_in_ms'
        ]


class ReportScheduleSerializer(serializers.ModelSerializer):
    created_by_username = serializers.CharField(source='created_by.username', read_only=True)
    
    class Meta:
        model = ReportSchedule
        fields = [
            'id', 'report_type', 'frequency', 'day_of_week', 'day_of_month',
            'time', 'recipient_emails', 'is_active', 'created_by',
            'created_by_username', 'created_at', 'last_run', 'next_run'
        ]
        read_only_fields = ['id', 'created_at', 'last_run', 'next_run', 'created_by']


class DashboardWidgetSerializer(serializers.ModelSerializer):
    class Meta:
        model = DashboardWidget
        fields = [
            'id', 'widget_type', 'title', 'size', 'position',
            'is_visible', 'refresh_interval', 'settings', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class DashboardDetailSerializer(serializers.ModelSerializer):
    widgets = DashboardWidgetSerializer(many=True, read_only=True)
    user_username = serializers.CharField(source='user.username', read_only=True)
    
    class Meta:
        model = Dashboard
        fields = [
            'id', 'title', 'description', 'layout', 'is_public',
            'user_username', 'created_at', 'updated_at', 'widgets'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class DashboardSerializer(serializers.ModelSerializer):
    user_username = serializers.CharField(source='user.username', read_only=True)
    
    class Meta:
        model = Dashboard
        fields = [
            'id', 'title', 'description', 'layout', 'is_public',
            'user_username', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class ReportMetadataSerializer(serializers.ModelSerializer):
    last_viewed_by_username = serializers.CharField(source='last_viewed_by.username', read_only=True)
    
    class Meta:
        model = ReportMetadata
        fields = [
            'id', 'report', 'query_count', 'total_records',
            'view_count', 'last_viewed_by', 'last_viewed_by_username',
            'last_viewed_at', 'is_cached', 'cache_expires_at'
        ]
        read_only_fields = ['id', 'view_count', 'last_viewed_by', 'last_viewed_at']
