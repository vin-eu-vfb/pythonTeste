import os
import shutil
pasta = r"C:\Users\rm102\Downloads"

arquivos= os.listdir(pasta)

for arquivo in arquivos:
    caminho_arquivo = os.path.join(pasta, arquivo)
    if arquivo.endswith (".bin"):
        if not os.path.exists ("BIN"):
            os.makedirs("BIN")
        shutil.move(caminho_arquivo, f"BIN/{arquivo}")

            
    if arquivo.endswith (".pdf") :
        if not os.path.exists ("PDFs"):
            os.makedirs("PDFs")
        shutil.move(caminho_arquivo, f"PDFs/{arquivo}")

    if arquivo.endswith (".jpeg") or arquivo.endswith(".png") or arquivo.endswith(".HEIC") or arquivo.endswith(".img") or arquivo.endswith(".jpg"):
        if not os.path.exists ("JPEG"):
            os.makedirs("JPEG")
        shutil.move(caminho_arquivo, f"JPEG/{arquivo}")   

    if arquivo.endswith (".c") or arquivo.endswith(".o") or arquivo.endswith(".exe"):
            if not os.path.exists ("Cprogs"):
                os.makedirs("Cprogs")
            shutil.move(caminho_arquivo, f"Cprogs/{arquivo}") 