Script de Gerenciamento de Backups Valcann 💻
Este projeto contém um script em Python para automatizar o gerenciamento de arquivos de backup. O script foi desenvolvido para resolver o desafio proposto pela Valcann, focado em listar, filtrar e mover arquivos com base em critérios de data.

Funcionalidades ✨
O script realiza as seguintes operações de forma automatizada:

Listagem de arquivos: Lista todos os arquivos (nome, tamanho, data de criação e data da última modificação) no diretório de origem (/home/valcann/backupsFrom).

Log de listagem: Salva o resultado da listagem inicial em um arquivo de log chamado backupsFrom.log, localizado em /home/valcann/.

Remoção de arquivos antigos: 🗑️ Exclui permanentemente todos os arquivos que foram criados há mais de 3 dias.

Cópia de arquivos recentes: 📂 Copia os arquivos criados há 3 dias ou menos para o diretório de destino (/home/valcann/backupsTo).

Log de cópia: Salva o resultado da operação de cópia em um arquivo de log chamado backupsTo.log, também em /home/valcann/.

Requisitos 🛠️
Python 3.x

Os diretórios /home/valcann/backupsFrom e /home/valcann/backupsTo devem existir no sistema.

Como Executar ▶️
Clone este repositório para a sua máquina local.

Navegue até o diretório do projeto.

Execute o script Python a partir do terminal:

Bash

python desafio_valcann.py
Estrutura do Projeto 🌲
A seguir, uma visão geral dos principais componentes do projeto:

.
├── desafio_valcann.py  # Script principal em Python
├── README.md              # Este arquivo
└── backupsFrom/           # Diretório de origem (simulado)
└── backupsTo/             # Diretório de destino (simulado)
└── backupsFrom.log        # Log de listagem de arquivos
└── backupsTo.log          # Log de cópia de arquivos
