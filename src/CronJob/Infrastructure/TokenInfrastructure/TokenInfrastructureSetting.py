from enum import Enum
from dotenv import load_dotenv
import os

from Core.Application.Helpers.EncryptDecryptCredentials import EncryptDecryptCredentials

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

credential_encryptor = EncryptDecryptCredentials()

class TokenInfrastructureSetting(str, Enum):
    #AUTH ONPREMISE
    OMPREMISE_URL_EXPERIENCE_PAYMENT_SERVICES:str = os.getenv('OMPREMISE_URL_EXPERIENCE_PAYMENT_SERVICES')
    PAYMENT_SERVICES_AUTH_USER:str = credential_encryptor.desencriptar(os.getenv('PAYMENT_SERVICES_AUTH_USER'))
    PAYMENT_SERVICES_AUTH_PASS:str = credential_encryptor.desencriptar(os.getenv('PAYMENT_SERVICES_AUTH_PASS'))
