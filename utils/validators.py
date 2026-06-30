import re

class ValidadorRFC:
    """Validador de RFC para Persona Física y Persona Moral"""
    
    @staticmethod
    def validar_rfc_persona_moral(rfc):
        """
        Valida RFC de Persona Moral
        Formato: 3 letras + 6 números + 3 dígitos (letras/números) = 12 caracteres
        Ejemplo: ABC123456789
        """
        if not rfc:
            return False, "El RFC es obligatorio"
        
        rfc = rfc.upper().strip()
        
        if len(rfc) != 12:
            return False, f"El RFC de Persona Moral debe tener 12 caracteres (tiene {len(rfc)})"
        
        patron = r'^[A-Z]{3}[0-9]{6}[A-Z0-9]{3}$'
        if not re.match(patron, rfc):
            return False, "Formato incorrecto. Debe ser: 3 letras + 6 números + 3 alfanuméricos"
        
        return True, "RFC válido"
    
    @staticmethod
    def validar_rfc_persona_fisica(rfc):
        """
        Valida RFC de Persona Física
        Formato: 4 letras + 6 números + 3 dígitos (letras/números) = 13 caracteres
        Ejemplo: ABCD123456789
        """
        if not rfc:
            return False, "El RFC es obligatorio"
        
        rfc = rfc.upper().strip()
        
        if len(rfc) != 13:
            return False, f"El RFC de Persona Física debe tener 13 caracteres (tiene {len(rfc)})"
        
        patron = r'^[A-Z]{4}[0-9]{6}[A-Z0-9]{3}$'
        if not re.match(patron, rfc):
            return False, "Formato incorrecto. Debe ser: 4 letras + 6 números + 3 alfanuméricos"
        
        return True, "RFC válido"
    
    @staticmethod
    def validar_rfc(tipo_persona, rfc):
        """Valida RFC según el tipo de persona"""
        if tipo_persona == "Moral":
            return ValidadorRFC.validar_rfc_persona_moral(rfc)
        elif tipo_persona == "Fisica":
            return ValidadorRFC.validar_rfc_persona_fisica(rfc)
        else:
            return False, "Tipo de persona no válido"