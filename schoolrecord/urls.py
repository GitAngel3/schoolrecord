
from student import views
from django.urls import path

urlpatterns = [
        path('/',views.student_list,name='student_list'),
        path('add/',views.add_student,name='add_student'),
        path('update/<int:id>/',views.edit_student,name='edit_student'),
        path('delete/<int:id>/',views.delete_student,name='delete_student'),
             
    ]