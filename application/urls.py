"""
URL configuration for GameReview project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from application import views
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', views.user_login,name='login'),
    # path('login/', views.login_user,name='login'),
    path('user_signup/', views.user_signup,name='signup'),
    path('', views.home,name='home'),
    path('Counter_Strike/', views.Game_1,name='Game_1'),
    path('Amenti/', views.Game_2,name='Game_2'),
    path('RDR2/', views.Game_3,name='Game_3'),
    path('Assassin_Creed_Od/', views.Game_4,name='Game_4'),
    path('CallOfDutyMW/', views.Game_5,name='Game_5'),
    path('NFS_Payback/', views.Game_6,name='Game_6'),
    path('Black_Myth_Wukong/', views.Game_7,name='Game_7'),
    path('Uncharted_4/', views.Game_8,name='Game_8'),
    path('Kamala:Horror Game/', views.Game_9,name='Game_9'),
    path('reg_form/', views.reg_form,name='Registration'),
    # path('registration/', views.register_user,name='registration'),
    path('dashboard/', views.dashboard,name='dashboard'),
    path('table/', views.enq_tables,name='enq_tables'),
    path('Fantasy Commander/', views.Fantasy_news,name='Fantasy_news'),
    path('LOK/', views.Legacy_news,name='Legacy_news'),
    path('Marvel Rival/', views.MarvelR_news,name='MarvelR_news'),
    path('Gta6/', views.Gta6_news,name='Gta6_news'),
    path('Xbox/', views.Xbox_news,name='Xbox_news'),
    path('delete/<int:id>/', views.delete_record, name ='delete_record'),
    path('edit/<int:id>/', views.edit_record, name ='edit_record'),
    path('update/<int:id>/', views.update_record, name ='update_record'),
    path('logout/', views.logout_user,name='logout'),
    path('student_data/', views.student_data.as_view(), name ='student_data'),
    path('api/online-users/', views.get_online_users, name='online_users'),
    path('change_password/', views.change_password, name='change_password'),
]
