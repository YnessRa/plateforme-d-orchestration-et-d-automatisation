from ctypes.wintypes import tagRECT
from django.db import models

class CreateL3VPN (models.Model ) :
    VRF=models.CharField(max_length=200)
    Route_Distangushers=models.CharField(max_length=200)
    Route_Target=models.CharField(max_length=200)
    nbr_Routeur_Configured=models.CharField(max_length=200)
    OSPF_ID=models.CharField(max_length=200)


    
class AddClient (models.Model ) :
    Router_PE=models.CharField(max_length=200)
    Interface_PE_CE=models.CharField(max_length=200)
    IP_Interface_PE_CE=models.CharField(max_length=200)
    Router_CE=models.CharField(max_length=200)
    Interface_CE_PE=models.CharField(max_length=200)
    Network_CE_PE=models.CharField(max_length=200)


class EIGRP_Model(models.Model ) :
    Router=models.CharField(max_length=200)
    Network=models.CharField(max_length=200)

class RIP_Model(models.Model ) :
    Router=models.CharField(max_length=200)
    Network=models.CharField(max_length=200)

class OSPF_Model(models.Model ) :
    Router=models.CharField(max_length=200)
    Network=models.CharField(max_length=200)

class BGP_Model(models.Model ) :
    Router=models.CharField(max_length=200)
    Network=models.CharField(max_length=200)

class IP_Model(models.Model ) :
    Router_PE=models.CharField(max_length=200)
    Router=models.CharField(max_length=200)
    Interface=models.CharField(max_length=200)
    Decriptions=models.CharField(max_length=200)
    IP_Address=models.CharField(max_length=200)
    Mask=models.CharField(max_length=200)

class Hostname_PE_Model(models.Model ) :
    Router=models.CharField(max_length=200)
    New_Hostname=models.CharField(max_length=200)


class Configuration_Results_Model(models.Model ) :
    Router=models.CharField(max_length=200)
    Verication=models.CharField(max_length=200)
