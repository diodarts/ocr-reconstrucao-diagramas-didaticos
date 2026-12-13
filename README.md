# Extração de Textos de Diagramas e Fluxogramas via OCR

Utilitário em **Python** desenvolvido para acelerar a reconstrução vetorial de organogramas, mapas mentais e fluxogramas enviados em formato de imagem para diagramação editorial.

## Problema Resolvido
A redigitação manual de textos contidos em diagramas rasterizados (PNG/JPG) consome tempo elevado e está sujeita a erros de transcrição. Este script automatiza a leitura óptica e exporta o conteúdo textual pronto para vetorização no Illustrator/InDesign.

## Funcionalidades
- Pré-processamento de imagem em escala de cinza com realce de contraste via **Pillow (PIL)**.
- Reconhecimento óptico de caracteres em língua portuguesa utilizando **Tesseract OCR**.
- Exportação automática dos blocos extraídos para arquivo `.txt` codificado em UTF-8.

## Tecnologias Utilizadas
- Python 3
- Tesseract OCR (`pytesseract`)
- Pillow (`PIL`)

## Como Usar
```bash
pip install pillow pytesseract
# Instale também o Tesseract OCR com o pacote de idioma português (por)
python extrair_texto_diagrama.py caminho/da/imagem.png
```
O texto extraído é salvo como `imagem_ocr.txt` ao lado da imagem original.

## Autor
**Diego Rodrigo Silva Viana**
