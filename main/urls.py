from django.urls import path,include

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('students/', views.student_List, name='students'),
    path('add/',views.add_student,name="add_student"),
    path('edit/<int:id>/',views.edit_student,name="edit_student"),
    path('delete/<int:id>',views.delete_student,name="delete_student"),
    path('register/',views.register_user,name="register_user"),
    path('login/',views.login_user,name="login_user"),
    path("logout/",views.logout_user,name="logout_user"),
    path("api/students/",views.student_api,name="student_api"),
    path("api/student/<int:id>",views.student_api),
]

