from rest_framework.permissions import BasePermission

class RoleBasedPermission(BasePermission):

    def has_permission(self, request, view):
        user = request.user

        # If not logged in
        if not user.is_authenticated:
            return False

        # Admin → full access
        if user.role == 'admin':
            return True

        # Analyst → read-only + allowed endpoints
        if user.role == 'analyst':
            if request.method in ['GET']:
                return True
            return False

        # Viewer → only read
        if user.role == 'viewer':
            return request.method == 'GET'

        return False