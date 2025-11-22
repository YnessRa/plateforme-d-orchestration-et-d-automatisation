from django.urls import path
from . import views
from django.contrib.auth import views as auth_view

urlpatterns = [
    path('', auth_view.LoginView.as_view(template_name='service/login.html'), name="login"),
    path('home/', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
    path('logout/', auth_view.LogoutView.as_view(template_name='service/logout.html'), name="logout"),
    path('createL3VPN/', views.createL3VPN, name='createL3VPN'),
    path('addClient/', views.addClient, name='addClient'),
    path('EIGRP/', views.EIGRP, name='EIGRP'),
    path('RIP/', views.EIGRP, name='RIP'),
    path('OSPF/', views.OSPF, name='OSPF'),
    path('BGP/', views.BGP, name='BGP'),
    path('IP/', views.IP, name='IP'),
    path('Hostname_PE/', views.Hostname_PE, name='Hostname_PE'),
    path(  'Configuration_Results /', views.Configuration_Results , name='Configuration_Results'),
  


]