# automacao-fiscal-xml

#  Automação de Envio Fiscal (XML) via E-mail

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Status](https://img.shields.io/badge/Status-Concluído-green?style=for-the-badge)

Solução de **RPA (Robotic Process Automation)** desenvolvida em Python para automatizar o envio mensal de arquivos XML (NFC-e/NF-e) de uma empresa de varejo para a contabilidade.

O script elimina a intervenção manual, garantindo que os arquivos fiscais do mês anterior sejam compactados e enviados automaticamente no primeiro dia de cada mês, evitando multas e atrasos.

##  Funcionalidades

- **Inteligência Temporal:** Detecta automaticamente a data atual e calcula o mês anterior (ex: se executado em Janeiro/2026, busca os arquivos de Dezembro/2025).
- **Navegação Dinâmica:** Percorre a estrutura de pastas organizada por `Ano/Mês` (ex: `...\2026\01`).
- **Compactação Automática:** Localiza apenas os arquivos `.xml` e gera um arquivo `.zip` pronto para envio.
- **Envio via SMTP:** Conecta-se ao servidor de e-mail (Gmail) e envia o relatório com assunto e corpo padronizados.
- **Resiliência:** Tratamento de erros para diretórios inexistentes ou vazios.
- **Limpeza:** Remove o arquivo `.zip` temporário após o envio para economizar espaço em disco.

##  Tecnologias

O projeto utiliza apenas bibliotecas nativas do Python, facilitando a implantação em qualquer máquina Windows sem necessidade de gerenciadores de pacotes (`pip`).

- `os`: Manipulação de diretórios e arquivos.
- `zipfile`: Criação de arquivos compactados.
- `smtplib`: Protocolo de envio de e-mails.
- `datetime`: Cálculos de datas e viradas de mês/ano.
- `email.mime`: Construção de e-mails com anexos.

##  Configuração

Para utilizar este script, clone o repositório e edite as variáveis no início do arquivo `.py` com seus dados:

```python
# --- CONFIGURAÇÕES ---
DIRETORIO_RAIZ = r"C:\Caminho\Para\Seus\XMLs" 
EMAIL_REMETENTE = "seu_email@gmail.com"
SENHA_APP = "sua_senha_de_app_aqui" # Gere uma Senha de App no Google
EMAIL_CONTADOR = "email_do_contador@dominio.com"
```
```
C:\SISTEMA\XMLS\      <-- Seu DIRETORIO_RAIZ
│
├── 2025\
│   ├── 12\           <-- Script busca aqui em Janeiro/2026
│   │   ├── nota01.xml
│   │   └── nota02.xml
│
└── 2026\
    ├── 01\
    │   ├── ...
```

##  Como Agendar (Windows Task Scheduler)
Para automação total, configure o Agendador de Tarefas do Windows:

Crie uma nova tarefa para rodar Mensalmente (todo dia 01).

Na aba Ações, configure:

Programa: O caminho do executável do Python (ex: C:\Python312\python.exe).

Argumentos: O caminho do script entre aspas (ex: "C:\Scripts\automacao_xml.py").

Na aba Configurações, marque a opção:

"Executar a tarefa o mais cedo possível após um início agendado ter sido perdido".

Isso garante o envio mesmo que o dia 01 caia em um domingo ou feriado (computador desligado).

 ## Licença
Este projeto foi desenvolvido para fins de estudo e aplicação real. Sinta-se à vontade para utilizar e modificar conforme sua necessidade.

Desenvolvido por **Samyla Sotero**
