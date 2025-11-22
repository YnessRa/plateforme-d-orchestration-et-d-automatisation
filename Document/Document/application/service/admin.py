from django.contrib import admin

from service.models import CreateL3VPN

# Register your models here.
from .models import CreateL3VPN
admin.site.register(CreateL3VPN)

from .models import AddClient
admin.site.register(AddClient)

from .models import EIGRP_Model
admin.site.register(EIGRP_Model)

from .models import RIP_Model
admin.site.register(RIP_Model)

from .models import OSPF_Model
admin.site.register(OSPF_Model)

from .models import BGP_Model
admin.site.register(BGP_Model)

from .models import IP_Model
admin.site.register(IP_Model)

from .models import Hostname_PE_Model
admin.site.register(Hostname_PE_Model)

from .models import Configuration_Results_Model
admin.site.register(Configuration_Results_Model)

