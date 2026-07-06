import qrcode
from io import BytesIO
import base64
import uuid
from datetime import datetime

def generer_numero_unique():
    """Génère un ID unique pour les citoyens"""
    return f"CIT-{datetime.now().strftime('%Y%m%d')}-{uuid.uuid4().hex[:6].upper()}"

def generer_numero_naissance():
    """Génère un numéro d'acte de naissance unique"""
    from .models import ActeNaissance
    annee = datetime.now().year
    count = ActeNaissance.objects.filter(numero__startswith=f'NAI-{annee}').count() + 1
    return f"NAI-{annee}-{str(count).zfill(6)}"

def generer_numero_residence():
    """Génère un numéro d'attestation de résidence unique"""
    from .models import ActeResidence
    annee = datetime.now().year
    count = ActeResidence.objects.filter(numero__startswith=f'RES-{annee}').count() + 1
    return f"RES-{annee}-{str(count).zfill(6)}"

def generer_numero_deces():
    """Génère un numéro d'acte de décès unique"""
    from .models import ActeDeces
    annee = datetime.now().year
    count = ActeDeces.objects.filter(numero__startswith=f'DEC-{annee}').count() + 1
    return f"DEC-{annee}-{str(count).zfill(6)}"

def generer_numero_mariage():
    """Génère un numéro d'acte de mariage unique"""
    from .models import ActeMariage
    annee = datetime.now().year
    count = ActeMariage.objects.filter(numero__startswith=f'MAR-{annee}').count() + 1
    return f"MAR-{annee}-{str(count).zfill(6)}"

def generer_code_qr(obj):
    """Génère un QR Code pour un document"""
    qr_data = f"{obj.__class__.__name__}:{obj.numero}"
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(qr_data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    
    buffer = BytesIO()
    img.save(buffer, format='PNG')
    image_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
    buffer.close()
    
    return f"data:image/png;base64,{image_base64}"