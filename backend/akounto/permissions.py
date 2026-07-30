"""
Custom permission classes for role-based access control.
"""
from rest_framework.permissions import BasePermission, IsAuthenticated


class IsAdmin(IsAuthenticated):
    """Only admin users can access."""
    
    def has_permission(self, request, view):
        return super().has_permission(request, view) and request.user.role == 'admin'


class IsVendor(IsAuthenticated):
    """Only vendor users can access."""
    
    def has_permission(self, request, view):
        return super().has_permission(request, view) and request.user.role == 'vendor'


class IsClient(IsAuthenticated):
    """Only client users can access."""
    
    def has_permission(self, request, view):
        return super().has_permission(request, view) and request.user.role == 'client'


class IsVendorOrAdmin(IsAuthenticated):
    """Only vendor or admin users can access."""
    
    def has_permission(self, request, view):
        return (super().has_permission(request, view) and 
                request.user.role in ['vendor', 'admin'])


class IsClientOrAdmin(IsAuthenticated):
    """Only client or admin users can access."""
    
    def has_permission(self, request, view):
        return (super().has_permission(request, view) and 
                request.user.role in ['client', 'admin'])


class IsVendorOwner(BasePermission):
    """
    Vendor can only modify their own items.
    Admin can modify any item.
    """
    
    def has_object_permission(self, request, view, obj):
        # Admin can access any item
        if request.user.role == 'admin':
            return True
        
        # Vendor can only access their own items
        if request.user.role == 'vendor':
            return obj.vendor == request.user
        
        return False


class IsOwnerOrAdmin(BasePermission):
    """
    User can only modify their own records.
    Admin can modify any record.
    """
    
    def has_object_permission(self, request, view, obj):
        # Admin can access anything
        if request.user.role == 'admin':
            return True

        # Generic ownership checks for common naming patterns
        if hasattr(obj, 'user') and getattr(obj, 'user') == request.user:
            return True
        if hasattr(obj, 'created_by') and getattr(obj, 'created_by') == request.user:
            return True
        if hasattr(obj, 'recorded_by') and getattr(obj, 'recorded_by') == request.user:
            return True
        if hasattr(obj, 'who_paid') and getattr(obj, 'who_paid') == request.user:
            return True
        if hasattr(obj, 'client_vendor') and getattr(obj, 'client_vendor') == request.user:
            return True
        if hasattr(obj, 'vendor') and getattr(obj, 'vendor') == request.user:
            return True
        if hasattr(obj, 'client') and getattr(obj, 'client') == request.user:
            return True

        return False


class IsPurchaseCreatorOrAdmin(BasePermission):
    """
    User who created the purchase or admin can access.
    """
    
    def has_object_permission(self, request, view, obj):
        if request.user.role == 'admin':
            return True
        
        # Check if user is the one who created the purchase
        return obj.created_by == request.user or obj.vendor == request.user


class IsSaleRelatedOrAdmin(BasePermission):
    """
    Vendor or client involved in sale, or admin can access.
    """
    
    def has_object_permission(self, request, view, obj):
        if request.user.role == 'admin':
            return True
        
        # Vendor can see their own sales
        if request.user.role == 'vendor':
            return obj.vendor == request.user
        
        # Client can see their own sales
        if request.user.role == 'client':
            return obj.client == request.user
        
        return False
