import fitz
from PIL import Image
import os

def inserer_signature_pymupdf(pdf_path, signature_path, page_num, x, y, output_path,scale=1.0):
    try:
        # Vérifier que les fichiers existent
        if not os.path.exists(pdf_path):
            raise FileNotFoundError(f"PDF introuvable: {pdf_path}")
        if not os.path.exists(signature_path):
            raise FileNotFoundError(f"Signature introuvable: {signature_path}")
        
        # Ouvrir le PDF
        doc = fitz.open(pdf_path)
        
        # Vérifier le numéro de page
        if page_num < 1 or page_num > len(doc):
            raise ValueError(f"Page {page_num} inexistante. Le PDF a {len(doc)} pages.")
        
        page = doc[page_num - 1]
        
        # Créer un rectangle pour positionner l'image
        rect = fitz.Rect(x, y, x + 100, y + 50)
        
        # Insérer l'image
        page.insert_image(rect, filename=signature_path)
        
        # Sauvegarder
        doc.save(output_path)
        doc.close()
        
        print(f"✅ Signature insérée avec succès dans {output_path}")
        return True
        
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return False

# Test
if __name__ == "__main__":
    inserer_signature_pymupdf(
        pdf_path="document.pdf",
        signature_path="signature.png", 
        page_num=1,
        x=500,
        y=500,
        output_path="document_signe.pdf"
    )