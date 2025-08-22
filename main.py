import os
import shutil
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
    ".pdf", ".jpg", ".jpeg", ".png", ".gif",
    ".doc", ".docx", ".xls", ".xlsx", ".txt"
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
# 4. Perguntar se vai mover ou copiar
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
# 6. Organizar por ano/mês
# ---------------------------
print(f"\n🚀 Iniciando {'movimentação' if acao == 'm' else 'cópia'} de {len(arquivos)} arquivos...")
print("=" * 60)

for i, arquivo in enumerate(arquivos, 1):
    # Mostrar progresso
    percentual = (i / len(arquivos)) * 100
    barra = "█" * int(percentual / 5) + "░" * (20 - int(percentual / 5))
    print(f"\r📁 [{barra}] {i}/{len(arquivos)} ({percentual:.1f}%) - Processando: {arquivo.name}", end="", flush=True)
    
    timestamp = arquivo.stat().st_mtime
    data = datetime.fromtimestamp(timestamp)
    ano = str(data.year)
    mes = str(data.month).zfill(2)

    # Criar a pasta destino final
    pasta_final = pasta_destino_base / ano / mes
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
            print(f"\r✅ [{barra}] {i}/{len(arquivos)} ({percentual:.1f}%) - Movido: {arquivo.name}")
        else:
            shutil.copy2(str(arquivo), str(novo_caminho))
            print(f"\r✅ [{barra}] {i}/{len(arquivos)} ({percentual:.1f}%) - Copiado: {arquivo.name}")
    except Exception as e:
        print(f"\r❌ [{barra}] {i}/{len(arquivos)} ({percentual:.1f}%) - Erro ao processar: {arquivo.name} - {e}")

print("\n" + "=" * 60)

print("\n🎉 Organização concluída com sucesso!")
print(f"📂 Arquivos organizados em: {pasta_destino_base}")
