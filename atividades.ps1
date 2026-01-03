# verifica existencia do ambiente virtual
if (-not (Test-Path -Path ".\venv")) {
    # criação do ambiente virtual
    python -m venv venv
    # verifica se requirements.txt existe
    if (-not (Test-Path -Path ".\requirements.txt")) {
        Write-Host "Arquivo requirements.txt nao encontrado."
        exit 1
    }
    # instalação dos pacotes necessário em requirements.txt
    .\venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    deactivate
}

# ativação do ambiente virtual
.\venv\Scripts\Activate.ps1

# execução do script de atividades
# nome do arquivo de ativido vindo de argumento
$arquivoAtividade = $args[0]
if (-not $arquivoAtividade) {
    Write-Host "Por favor, forneça o nome do arquivo de atividade como argumento."
    exit 1
}
python $arquivoAtividade

# desativação do ambiente virtual
deactivate