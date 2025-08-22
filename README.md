# 📁 Organizador de Arquivos Python

Um script Python inteligente para organizar automaticamente arquivos por data ou por tipo, com interface amigável e barra de progresso em tempo real.

## ✨ Funcionalidades

-   **🕒 Organização por Data**: Agrupa arquivos por ano/mês
-   **📂 Organização por Tipo**: Categoriza por extensão (imagens, documentos, vídeos, etc.)
-   **⚡ Mover ou Copiar**: Escolha entre recortar ou duplicar arquivos
-   **📊 Barra de Progresso**: Acompanhe o progresso em tempo real
-   **🔄 Evita Sobrescrita**: Renomeia automaticamente arquivos duplicados
-   **📈 Estatísticas**: Resumo completo da operação
-   **🎯 Extensões Suportadas**: Suporte para mais de 30 tipos de arquivo

## 🚀 Como Usar

### 1. Instalação

```bash
# Clone o repositório
git clone [url-do-repositorio]
cd organizar-arquivos-py

# Ative o ambiente virtual (se existir)
# Windows
.venv\Scripts\activate
# Linux/Mac
source .venv/bin/activate

# Instale as dependências
pip install -r requirements.txt
```

### 2. Execução

```bash
python main.py
```

### 3. Fluxo de Uso

1. **Digite o caminho da pasta** que deseja organizar
2. **Escolha a pasta de destino** (ou deixe vazio para criar "Organizados")
3. **Selecione o tipo de organização**:
    - `D` = Por data (ano/mês)
    - `T` = Por tipo de arquivo
4. **Escolha a ação**:
    - `M` = Mover (recortar)
    - `C` = Copiar
5. **Confirme a operação** e acompanhe o progresso!

## 📁 Tipos de Organização

### Por Data (D)

```
Organizados/
├── 2025/
│   ├── 01/  # Janeiro
│   ├── 02/  # Fevereiro
│   └── 03/  # Março
└── 2024/
    ├── 12/  # Dezembro
    └── 11/  # Novembro
```

### Por Tipo (T)

```
Organizados/
├── Imagens/          # .jpg, .png, .gif, .psd, .svg
├── PDFs/             # .pdf
├── Documentos/       # .doc, .docx
├── Planilhas/        # .xls, .xlsx, .csv
├── Textos/           # .txt, .rtf, .md
├── Vídeos/           # .mp4, .avi, .mov, .mkv
├── Áudios/           # .mp3, .wav, .flac, .aac
├── JSONs/            # .json, .xml, .yaml, .yml
├── Compactados/      # .zip, .rar, .7z, .tar
├── Executáveis/      # .exe, .msi, .bat, .cmd
├── WordPress/        # .wpress
├── Moodle/           # .mbz
├── Bancos de Dados/  # .sql
└── Outros/           # Extensões não categorizadas
```

## 🔧 Extensões Suportadas

### Imagens

-   `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.tiff`, `.webp`
-   `.psd` (Adobe Photoshop), `.svg` (vetores)

### Documentos

-   `.pdf` (PDFs)
-   `.doc`, `.docx` (Microsoft Word)
-   `.xls`, `.xlsx`, `.csv` (Microsoft Excel)
-   `.txt`, `.rtf`, `.md` (textos)

### Mídia

-   **Vídeos**: `.mp4`, `.avi`, `.mov`, `.wmv`, `.flv`, `.mkv`, `.webm`
-   **Áudios**: `.mp3`, `.wav`, `.flac`, `.aac`, `.ogg`, `.wma`

### Dados e Configuração

-   `.json`, `.xml`, `.yaml`, `.yml`
-   `.sql` (bancos de dados)
-   `.mbz` (Moodle)

### Arquivos de Sistema

-   `.zip`, `.rar`, `.7z`, `.tar`, `.gz`, `.bz2`, `.xz` (compactados)
-   `.exe`, `.msi`, `.bat`, `.cmd`, `.com` (executáveis)
-   `.wpress` (WordPress)

## ⚙️ Configurações

### Sleep de Progresso

Para visualizar o progresso em tempo real, o script inclui um delay de 250ms:

```python
# Sleep para visualizar o progresso (comentar esta linha para velocidade normal)
time.sleep(0.25)
```

**Para velocidade máxima**: Comente a linha `time.sleep(0.25)`

## 📊 Exemplo de Saída

```
🚀 Iniciando cópia de 62 arquivos...
============================================================
📁 [████████████████████] 62/62 (100.0%) - Processando: ultimo_arquivo.pdf

✅ [████████████████████] 62/62 (100.0%) - Concluído!
============================================================

📊 RESUMO DA OPERAÇÃO:
   ✅ Arquivos processados com sucesso: 62
   📂 Pasta de destino: D:\Downloads D\Organizados
   🎯 Ação realizada: Cópia
   📁 Organização: Por tipo de arquivo

🎉 Organização concluída com sucesso!
```

## 🛠️ Requisitos

-   Python 3.7+
-   Bibliotecas padrão do Python (sem dependências externas)

## 🔍 Solução de Problemas

### Erro: "Esse diretório não existe"

-   Verifique se o caminho está correto
-   No Windows, use `D:\Pasta` ou `"D:\Pasta"` (as aspas são removidas automaticamente)

### Arquivos não aparecem

-   Verifique se as extensões estão na lista `extensoes`
-   O script só processa arquivos com extensões específicas

### Progresso muito lento

-   Comente a linha `time.sleep(0.25)` para velocidade máxima

## 🤝 Contribuições

Contribuições são bem-vindas! Algumas ideias:

-   Adicionar mais tipos de arquivo
-   Interface gráfica (GUI)
-   Organização por tamanho
-   Filtros personalizados
-   Backup automático

## 📝 Licença

Este projeto é de código aberto e está disponível sob a licença MIT.

## 👨‍💻 Autor

Desenvolvido com ❤️ para facilitar a organização de arquivos.

---

**💡 Dica**: Use a organização por tipo para manter sua pasta de downloads sempre organizada e fácil de navegar!
