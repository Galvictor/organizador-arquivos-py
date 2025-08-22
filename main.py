import os
import shutil
import time
from datetime import datetime
from pathlib import Path

# ---------------------------
# 1. Solicitar diretório de origem
# ---------------------------
origem_str = input("Digite o caminho completo da pasta que deseja organizar: ").strip().strip('"').strip("'")
pasta_origem = Path(origem_str)

if not pasta_origem.exists() or not pasta_origem.is_dir():
    print("❌ Esse diretório não existe ou não é uma pasta.")
    exit()

# ---------------------------
# 2. Perguntar diretório de destino
# ---------------------------
print("\nAgora informe onde deseja salvar os arquivos organizados.")
print("💡 Se deixar vazio, será criada a pasta 'Organizados' dentro do diretório de origem.")

destino_str = input("Digite o caminho da pasta de destino: ").strip().strip('"').strip("'")

if destino_str:
    pasta_destino_base = Path(destino_str)
else:
    pasta_destino_base = pasta_origem / "Organizados"

# Criar pasta destino (base) se não existir
if not pasta_destino_base.exists():
    print(f"📂 Criando pasta destino: {pasta_destino_base}")
    pasta_destino_base.mkdir(parents=True, exist_ok=True)

# ---------------------------
# 3. Listar arquivos elegíveis
# ---------------------------
extensoes = [
    ".pdf", ".jpg", ".jpeg", ".png", ".gif", ".psd",".svg",
    ".wpress",".exe",".mbz",".sql",".msi",
    ".doc", ".docx", ".xls", ".xlsx", ".txt", ".csv",
    ".mp4", ".avi", ".mov", ".wmv", ".flv", ".mkv", ".webm",
    ".mp3", ".wav", ".flac", ".aac", ".ogg", ".wma",
    ".json", ".xml", ".yaml", ".yml",
    ".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz",
    ".mp3", ".wav", ".flac", ".aac", ".ogg", ".wma",
    ".json", ".xml", ".yaml", ".yml",
    ".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz"
]

arquivos = [
    arq for arq in pasta_origem.iterdir()
    if arq.is_file() and arq.suffix.lower() in extensoes
]

if not arquivos:
    print("📂 Nenhum arquivo com as extensões especificadas foi encontrado nessa pasta.")
    exit()

def formatar_tamanho(tamanho_bytes):
    """Converte bytes para formato legível (KB, MB, GB)"""
    if tamanho_bytes < 1024:
        return f"{tamanho_bytes} B"
    elif tamanho_bytes < 1024 * 1024:
        return f"{tamanho_bytes / 1024:.1f} KB"
    elif tamanho_bytes < 1024 * 1024 * 1024:
        return f"{tamanho_bytes / (1024 * 1024):.1f} MB"
    else:
        return f"{tamanho_bytes / (1024 * 1024 * 1024):.1f} GB"

print("\n🔎 Arquivos que serão organizados:")
total_tamanho = 0
for arq in arquivos:
    tamanho = arq.stat().st_size
    total_tamanho += tamanho
    tamanho_formatado = formatar_tamanho(tamanho)
    print(f"  - {arq.name} ({tamanho_formatado})")

print(f"\n📊 Total: {len(arquivos)} arquivos, {formatar_tamanho(total_tamanho)}")

# ---------------------------
# 4. Perguntar tipo de organização
# ---------------------------
print("\n📁 Escolha o tipo de organização:")
print("   [D] Por data (ano/mês)")
print("   [T] Por tipo de arquivo (imagens, pdfs, docs, etc.)")

tipo_org = ""
while tipo_org not in ["d", "t"]:
    tipo_org = input("\nDigite D para data ou T para tipo: ").strip().lower()

# ---------------------------
# 5. Perguntar se vai mover ou copiar
# ---------------------------
acao = ""
while acao not in ["m", "c"]:
    acao = input("\nDeseja [M]over (recortar) ou [C]opiar os arquivos? (m/c): ").strip().lower()

# ---------------------------
# 5. Confirmar com usuário
# ---------------------------
confirmacao = input("Tem certeza que deseja continuar? (s/n): ").strip().lower()
if confirmacao != 's':
    print("❌ Operação cancelada pelo usuário.")
    exit()

# ---------------------------
# 6. Organizar arquivos
# ---------------------------
print(f"\n🚀 Iniciando {'movimentação' if acao == 'm' else 'cópia'} de {len(arquivos)} arquivos...")
print("=" * 60)

# Contadores para estatísticas
sucessos = 0
erros = 0

for i, arquivo in enumerate(arquivos, 1):
    # Mostrar progresso atual
    percentual = (i / len(arquivos)) * 100
    barra = "█" * int(percentual / 5) + "░" * (20 - int(percentual / 5))
    print(f"\r📁 [{barra}] {i}/{len(arquivos)} ({percentual:.1f}%) - Processando: {arquivo.name}", end="", flush=True)
    
    # Determinar pasta destino baseada no tipo de organização
    if tipo_org == "d":
        # Organização por data (ano/mês)
        timestamp = arquivo.stat().st_mtime
        data = datetime.fromtimestamp(timestamp)
        ano = str(data.year)
        mes = str(data.month).zfill(2)
        pasta_final = pasta_destino_base / ano / mes
    else:
        # Organização por tipo de arquivo
        extensao = arquivo.suffix.lower()
        if extensao in ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp', '.psd', '.svg']:
            pasta_final = pasta_destino_base / "Imagens"
        elif extensao in ['.pdf']:
            pasta_final = pasta_destino_base / "PDFs"
        elif extensao in ['.doc', '.docx']:
            pasta_final = pasta_destino_base / "Documentos"
        elif extensao in ['.xls', '.xlsx', '.csv']:
            pasta_final = pasta_destino_base / "Planilhas"
        elif extensao in ['.txt', '.rtf', '.md']:
            pasta_final = pasta_destino_base / "Textos"
        elif extensao in ['.mp4', '.avi', '.mov', '.wmv', '.flv', '.mkv', '.webm']:
            pasta_final = pasta_destino_base / "Vídeos"
        elif extensao in ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma']:
            pasta_final = pasta_destino_base / "Áudios"
        elif extensao in ['.json', '.xml', '.yaml', '.yml']:
            pasta_final = pasta_destino_base / "JSONs"
        elif extensao in ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2', '.xz']:
            pasta_final = pasta_destino_base / "Compactados"
        elif extensao in ['.exe', '.msi', '.bat', '.cmd', '.com']:
            pasta_final = pasta_destino_base / "Executáveis"
        elif extensao in ['.wpress']:
            pasta_final = pasta_destino_base / "WordPress"
        elif extensao in ['.sql']:
            pasta_final = pasta_destino_base / "Bancos de Dados"
        elif extensao in ['.mbz']:
            pasta_final = pasta_destino_base / "Moodle"
        else:
            pasta_final = pasta_destino_base / "Outros"

    # Criar a pasta destino final
    pasta_final.mkdir(parents=True, exist_ok=True)

    novo_caminho = pasta_final / arquivo.name

    # Evitar sobrescrever
    if novo_caminho.exists():
        base, ext = os.path.splitext(arquivo.name)
        i_arquivo = 1
        while True:
            novo_nome = f"{base}_{i_arquivo}{ext}"
            novo_caminho = pasta_final / novo_nome
            if not novo_caminho.exists():
                break
            i_arquivo += 1

    # Escolha do usuário: mover ou copiar
    try:
        if acao == "m":
            shutil.move(str(arquivo), str(novo_caminho))
            sucessos += 1
        else:
            shutil.copy2(str(arquivo), str(novo_caminho))
            sucessos += 1
    except Exception as e:
        erros += 1
        print(f"\r{' ' * 100}\r❌ Erro ao processar: {arquivo.name} - {e}")
    
    # Sleep para visualizar o progresso (comentar esta linha para velocidade normal)
    time.sleep(0.25)

# Limpar a linha de progresso e mostrar resumo
print(f"\r{' ' * 100}\r", end="")
print(f"\n✅ [{barra}] {len(arquivos)}/{len(arquivos)} (100.0%) - Concluído!")

print("\n" + "=" * 60)
print("\n📊 RESUMO DA OPERAÇÃO:")
print(f"   ✅ Arquivos processados com sucesso: {sucessos}")
if erros > 0:
    print(f"   ❌ Arquivos com erro: {erros}")
print(f"   📂 Pasta de destino: {pasta_destino_base}")
print(f"   🎯 Ação realizada: {'Movimentação' if acao == 'm' else 'Cópia'}")
print(f"   📁 Organização: {'Por data (ano/mês)' if tipo_org == 'd' else 'Por tipo de arquivo'}")

if erros == 0:
    print("\n🎉 Organização concluída com sucesso!")
else:
    print(f"\n⚠️  Organização concluída com {erros} erro(s). Verifique os arquivos com problema acima.")
