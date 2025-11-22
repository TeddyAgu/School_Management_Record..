from rest_framework import generics, status, filters
from rest_framework.response import Response
from django.db.models import Q
from .models import StudentProfile
from .serializers import StudentProfileSerializer

class StudentProfileList(generics.ListCreateAPIView):

    queryset = StudentProfile.objects.all()
    serializer_class = StudentProfileSerializer

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)

        return Response({'students': serializer.data})
        
 
    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response({'message': 'Student profile created successfully',
         'student': serializer.data},status=status.HTTP_201_CREATED, headers=headers)
    
class StudentProfileDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = StudentProfile.objects.all()
    serializer_class = StudentProfileSerializer
    lookup_field = 'pk'
    
    def retrieve(self, request, *args, **kwargs):
        student_profile = self.get_object()
        serializer = self.get_serializer(student_profile)

        return Response({'student':serializer.data})
    
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        student_profile = self.get_object()
        serializer = self.get_serializer(student_profile, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)

        return Response({
        'message': 'Student profile updated successfully',
        'student': serializer.data})

    def destroy(self, request, *args, **kwargs):
        student_profile = self.get_object()
        student_name = f"{student_profile.full_name}"
        student_profile.delete()
        return Response({'message': f'Student profile for {student_name} has been deleted.'},
         status=status.HTTP_200_OK)
 
 
class StudentProfileSearch(generics.ListAPIView):
    """
    Search students by name, phone, or level
    """
    queryset = StudentProfile.objects.all()
    serializer_class = StudentProfileSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    # ✅ FIXED: Use actual database fields, not properties
    search_fields = ['first_name', 'last_name', 'phone_number']
    ordering_fields = ['id', 'first_name', 'last_name', 'level']

    def get_queryset(self):
        queryset = StudentProfile.objects.all()
        
        # Get search parameters
        search_query = self.request.query_params.get('search', None)
        level = self.request.query_params.get('level', None)
        student_id = self.request.query_params.get('id', None)
        
        # Search by ID
        if student_id is not None:
            queryset = queryset.filter(id=student_id)
        
        # Search by text (name, phone)
        if search_query is not None:
            queryset = queryset.filter(
                Q(first_name__icontains=search_query) |
                Q(last_name__icontains=search_query) |
                Q(phone_number__icontains=search_query)
            )
        
        # Filter by level (exact match since it's an integer)
        if level is not None:
            queryset = queryset.filter(level=level)
        
        return queryset
    
    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        
        # Get search parameters
        search_params = {
            'search': request.query_params.get('search'),
            'level': request.query_params.get('level'),
            'id': request.query_params.get('id'),
        }
        
        # Remove None values
        search_params = {k: v for k, v in search_params.items() if v is not None}
        
        # Build response
        response_data = {
            'count': queryset.count(), 
            'students': serializer.data
        }
        
        # Add search info if filters were applied
        if search_params:
            response_data['search_params'] = search_params
            response_data['message'] = f'Found {queryset.count()} student(s) matching your search.'
        
        return Response(response_data)