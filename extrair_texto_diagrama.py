"""
Script: Extração de Textos de Diagramas e Fluxogramas via OCR
Autor: Diego Rodrigo Silva Viana
Descrição: Pré-processa imagens de esquemas didáticos e extrai blocos de texto
           utilizando Tesseract OCR para agilizar a reconstrução vetorial.
"""

import os
import sys
from PIL import Image, ImageOps, ImageEnhance
import pytesseract


def preprocessar_imagem(caminho_imagem: str) -> Image.Image:
    """Converte para escala de cinza e aumenta o contraste para melhorar a leitura do OCR."""
    img = Image.open(caminho_imagem)
    img_cinza = ImageOps.grayscale(img)
    realce = ImageEnhance.Contrast(img_cinza)
    img_contrastada = realce.enhance(2.0)
    return img_contrastada


def extrair_textos_diagrama(caminho_imagem: str, idioma: str = "por") -> str:
    """Executa OCR na imagem pré-processada e retorna o texto estruturado."""
    if not os.path.exists(caminho_imagem):
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho_imagem}")

    imagem_tratada = preprocessar_imagem(caminho_imagem)
    config_tesseract = "--psm 6"
    texto_extraido = pytesseract.image_to_string(
        imagem_tratada, lang=idioma, config=config_tesseract
    )
    return texto_extraido.strip()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python extrair_texto_diagrama.py <caminho_da_imagem>")
        sys.exit(1)

    arquivo_entrada = sys.argv[1]
    resultado = extrair_textos_diagrama(arquivo_entrada)

    arquivo_saida = os.path.splitext(arquivo_entrada)[0] + "_ocr.txt"
    with open(arquivo_saida, "w", encoding="utf-8") as f:
        f.write(resultado)

    print(f"Extração concluída! Texto salvo em: {arquivo_saida}")
