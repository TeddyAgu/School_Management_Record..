from django.urls import path
from . import views

urlpatterns = [
    path('students/', views .StudentProfileList.as_view(), name='student-profile-list'),
    path('students/<int:pk>/',views .StudentProfileDetail.as_view(), name='student-detail'),
    path('students/search/', views.StudentProfileSearch.as_view(), name='student-profile-search'),
    
]



'''
# 📚 **Student Profile API Documentation**

## **Base URL**
```
http://127.0.0.1:8000/api/students/
```

---

## **Available Endpoints**

### **1. List All Students**
**Endpoint:** `GET /api/students/`

**Description:** Retrieve a list of

'''