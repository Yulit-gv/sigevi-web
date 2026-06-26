import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key-change-this'
    BASE_PATH = r'C:\Grupo Constructor\SiGeVI_Control'
    EMPRESAS_PATH = os.path.join(BASE_PATH, 'Empresa')
    PROYECTOS_PATH = os.path.join(BASE_PATH, 'Proyectos')
    PLANTILLAS_PATH = os.path.join(BASE_PATH, 'Plantillas')
    BITACORA_PATH = os.path.join(BASE_PATH, 'bitacora.xlsx')
    MAX_PROJECT_NAME_LENGTH = 31
