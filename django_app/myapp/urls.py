from django.urls import path 
from django.conf.urls import url , include
from . import views
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.staticfiles.urls import staticfiles_urlpatterns

urlpatterns = [
    url('/setinterface', views.setinterface,name='setinterface.html'),
    url('/changehostname', views.changehostname,name='changehostname.html'),
    url('/test', views.test,name='test.html'),
    url('/rapport', views.rapport,name='rapport.html'),
    url('/deletevpn', views.deletevpn,name='deletevpn.html'),
    url('/addpseudowire',views.addpseudowire,name='addpseudowire.html'),
    url('/home',views.home,name='home.html'),
    url('/l2vpn',views.l2vpn,name='l2vpn.html'),   
    url('/l3vpn',views.l3vpn,name='l3vpn.html'), 
    url('/eigrp',views.eigrp,name='eigrp.html'), 

    url('', views.login, name='login.html'),
]

urlpatterns+= staticfiles_urlpatterns()