from rest_framework import permissions

class IsOwnerOrAdmin(permissions.BasePermission):
    '''
    - Admins: full access (list all, update/delete any)
    - Normal users: can view and modify only their own tasks
    '''
    def has_permission(self, request, view):
        # All authenticated users can access the view endpoints;
        # object-level checks are handled in has_object_permission
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        # SAFE methods: allow if owner or admin
        if request.user.is_staff:
            return True
        return obj.owner == request.user
