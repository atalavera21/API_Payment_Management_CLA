from enum import Enum
from dotenv import load_dotenv
import os
# ********************************************************************************************************          
# * Copyright © 2024 Caja Los Andes- All rights reserved.   
# * 
# * Info                  : Infraestructura para ir a Party-Reference-Data-Directory(cuenta cliente).
# *
# * By                    : Victor Jhampier Caxi Maquera
# * Email/Mobile/Phone    : victorjhampier@gmail.com | 968991*14
# *
# * Creation date         : 07/04/2023
# * 
# **********************************************************************************************************

class TokenInfrastructureSetting(str, Enum):
    #AUTH INTERNAL
    URL_CLOUD_CLUSTER_COGNITO_AUTH:str = os.getenv('URL_CLOUD_CLUSTER_COGNITO_AUTH')
    COGNITO_AUTH_CLIENT:str = os.getenv('COGNITO_AUTH_CLIENT')
    COGNITO_AUTH_CLIENT_COOKIE:str = os.getenv('COGNITO_AUTH_CLIENT_COOKIE')
    
    #AUTH ONPREMISE
    ONPREMISE_URL_AUTH:str = os.getenv('ONPREMISE_URL_AUTH')
    ONPREMISE_AUTH_CLIENT:str = os.getenv('ONPREMISE_AUTH_CLIENT')
    
    #AUTH ONPREMISE
    OMPREMISE_URL_EXPERIENCE_PAYMENT_SERVICES:str = os.getenv('OMPREMISE_URL_EXPERIENCE_PAYMENT_SERVICES')
    PAYMENT_SERVICES_AUTH_USER:str = os.getenv('PAYMENT_SERVICES_AUTH_USER')
    PAYMENT_SERVICES_AUTH_PASS:str = os.getenv('PAYMENT_SERVICES_AUTH_PASS')
