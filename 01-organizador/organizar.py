"""
Organizador simples de ficheiros.

Lê uma pasta no Windows e move ficheiros .pdf, .jpg, .png e .txt
para subpastas com o nome da extensão (pdf, jpg, png, txt).

Não apaga nada. Se o destino já tiver um ficheiro com o mesmo nome,
o original fica onde está.
"""

# pathlib trata caminhos de forma igual no Windows e noutros sistemas.
# shutil.move muda o ficheiro de pasta sem o apagar.
from pathlib import Path
import shutil


# --- Configuração -----------------------------------------------------------
# Muda este caminho para a pasta de testes que queres organizar.
# O "r" antes das aspas evita que a barra \ do Windows seja lida como escape.
PASTA_TESTES = Path(r"C:\Users\felip\OneDrive\Desktop\teste_organizador")

# Cada extensão vai para uma subpasta com este nome, dentro da pasta de testes.
EXTENSOES = {
    ".pdf": "pdf",
    ".jpg": "jpg",
    ".png": "png",
    ".txt": "txt",
}


def organizar(pasta: Path) -> None:
    """Move os ficheiros conhecidos para a subpasta da sua extensão."""

    # Sem a pasta de origem não há nada para ler. Não a criamos aqui:
    # assim o script não inventa uma pasta vazia sem o utilizador pedir.
    if not pasta.is_dir():
        print(f"A pasta não existe: {pasta}")
        print("Cria a pasta, mete lá os ficheiros e volta a correr o script.")
        return

    # iterdir lista só o que está directamente nesta pasta (não entra nas subpastas).
    # Assim os ficheiros já organizados não são movidos outra vez.
    for item in pasta.iterdir():
        # Pastas (incluindo pdf, jpg, png, txt) ficam quietas.
        if not item.is_file():
            continue

        # suffix devolve a extensão em minúsculas, por exemplo ".PDF" -> ".pdf".
        extensao = item.suffix.lower()
        nome_subpasta = EXTENSOES.get(extensao)

        # Extensões fora da lista (por exemplo .docx) são ignoradas.
        if nome_subpasta is None:
            print(f"Ignorado (extensão não tratada): {item.name}")
            continue

        # parents=True cria a subpasta e, se faltarem, as pastas acima dela.
        # exist_ok=True não dá erro se a subpasta já existir.
        destino_pasta = pasta / nome_subpasta
        destino_pasta.mkdir(parents=True, exist_ok=True)

        destino = destino_pasta / item.name

        # Se já houver um ficheiro com o mesmo nome, não substituímos.
        # Substituir apagaria o que já estava no destino.
        if destino.exists():
            print(f"Já existe, deixei no lugar: {item.name} -> {destino}")
            continue

        # move tira o ficheiro da pasta de testes e põe-no na subpasta.
        # O conteúdo mantém-se; só muda o caminho.
        shutil.move(str(item), str(destino))
        print(f"Movido: {item.name} -> {destino}")


# Este bloco só corre quando executas o ficheiro directamente
# (python organizar.py), e não quando outro script o importa.
if __name__ == "__main__":
    print(f"A organizar: {PASTA_TESTES}")
    organizar(PASTA_TESTES)
    print("Feito. Nenhum ficheiro foi apagado.")
