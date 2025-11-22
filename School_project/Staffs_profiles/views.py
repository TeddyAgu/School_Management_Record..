from django.shortcuts import render
from rest_framework import generics, status, filters
from rest_framework.response import Response    
from django.db.models import Q
from .models import StaffProfile
from .serializers import StaffProfileSerializer

class StaffProfileList(generics.ListCreateAPIView):
    queryset = StaffProfile.objects.all()
    serializer_class = StaffProfileSerializer

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)

        return Response({'staffs': serializer.data})
        
 
    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response({
            'message': 'Staff profile created successfully',
            'staff': serializer.data
         },status=status.HTTP_201_CREATED, headers=headers) 
    
class StaffProfileDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = StaffProfile.objects.all()
    serializer_class = StaffProfileSerializer
    lookup_field = 'pk'
    
    def retrieve(self, request, *args, **kwargs):
        staff_profile = self.get_object()
        serializer = self.get_serializer(staff_profile)
        return Response({'staff':serializer.data})
    
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        staff_profile = self.get_object()
        serializer = self.get_serializer(staff_profile, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)

        return Response({
        'message': 'Staff profile updated successfully',
        'staff': serializer.data})

    def destroy(self, request, *args, **kwargs):
        staff_profile = self.get_object()
        staff_name = f"{staff_profile.full_name}"
        staff_profile.delete()
        return Response({'message': f'Staff profile for {staff_name} has been deleted.'},
         status=status.HTTP_200_OK)

class StaffProfileSearch(generics.ListAPIView):
    """
    Search staffs by name, phone, or department
    """
    queryset = StaffProfile.objects.all()
    serializer_class = StaffProfileSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['first_name', 'last_name', 'phone_number', 'department']

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.query_params.get('search_staffs', None)
        department = self.request.query_params.get('department', None)
        staffs_id = self.request.query_params.get('staffs_id', None)


        if query:
            queryset = queryset.filter(
                Q(first_name__icontains=query) |
                Q(last_name__icontains=query) |
                Q(phone_number__icontains=query) |
                Q(department__icontains=query)
            )

        if department:
            queryset = queryset.filter(department__iexact=department)

        if staffs_id:
            queryset = queryset.filter(id=staffs_id)
        return queryset
    
    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)

        search_params ={
            'search_staffs': request.query_params.get('search_staffs', None),
            'department': request.query_params.get('department', None),
            'staffs_id:': request.query_params.get('staffs_id', None),
        }
        search_params = {k: v for k, v in search_params.items() if v is not None}

        response_data = {
            'staffs': serializer.data,
            'count': queryset.count() 
        }

        if search_params:
            if queryset.count() == 0:
                response_data['message'] = 'No staff profiles found matching your search criteria.'
            else:
                response_data['message'] = f'Found {queryset.count()} staff(s) matching your search.'

        return Response(response_data)