from rest_framework import permissions

class IsStaffEditorPermission(permissions.BasePermission):
    """
    superuser/admin and staff can post
    """
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_staff)
        

class IsAdminEditorPermission(permissions.BasePermission):
    """
    Only admin/superuser can post
    """
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        if request.method in permissions.SAFE_METHODS:
            return bool(request.user.is_staff or request.user.is_superuser)
        
        return bool(request.user.is_superuser)
    
class IsOwnerOnly(permissions.BasePermission):
    """
    Only object owner can update/delete.
    Others cannot modify.
    """
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        
        return obj.user == request.user