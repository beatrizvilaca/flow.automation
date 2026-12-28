# Flow Automação
O Flow Automação é um sistema de automação e processamento de documentos PDF desenvolvido principalmente em Python.

## Sobre o projeto
O Flow Automação surgiu de uma ideia para simplificar o processamento de documentos digitais, inspirado principalmente no trabalho da minha irmã, que é advogada. Muitas vezes, esses documentos precisam ser analisados um a um para localizar informações específicas, identificar conteúdo e manter esses dados organizados, mas esse processo pode consumir muito o tempo de quem está realizando esse trabalho manualmente. 
Assim, o Flow Automação é uma aplicação desenvolvida para facilitar e automatizar as etapas do processamento de documentos digitais. A proposta desse projeto é de receber um arquivo em PDF, extrair o texto, idenficar a categoria, localização determinadas informações e armazenar esses resultados para consultas futuras. 
Esse projeto também foi uma oportunidade de aplicar a programação, manipulação de arquivos, APIs e banco de dados em uma situação prática. A parte que mais achei complexa foi, sem dúvidas, relacionar o banco de dados com o main. 

## Funcionalidades
Com o Flow Automação, é possível realizar:
- Upload de documentos PDF;
- Extração automática de textos;
- Classificar os documentos em categorias como procuração, sentença, petição e contrato;
- Extrair informações relevantes como datas, CNPJs, número de processos;
- Armazenar as informações no banco de dados;
- Consultar documentos cadastrados no banco de dados;
- Buscar individualmente documentos por ID;
- Validar arquivos enviados (se estão em formato PDF).

## Tecnologias que foram utilizadas
- Python para desenvolver a aplicação;
- FastAPI para criar rotas e recursos por API;
- SQLite para armazenar os documentos e informações processadas sem a necessidade de configurar um servidor de banco de dados à parte;
- PyMuPDF para realizar a leitura dos arquivos PDF e extrair o texto;
- Regex para identificar padrões específicos como datas, CNPJs e números de processos;
- HTML, como estruturação da interface;
- CSS para estilização do dashboard.

## Estrutura do projeto
```text
flowautomation/
├── app/
│   ├── banco.py
│   ├── classificador.py
│   ├── extrator.py
│   └── main.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── uploads/
├── requirements.txt
└── README.md
```

Nessa estrutura, o banco de dados trata do armazenamento e de consultas, o classificador identifica o tipo de documento e o classifica, o extrator localiza informações no texto e o arquivo principal vai integrar essas funcionalidades. Já as pastas templates e static armazenam os arquivos HTML e CSS respectivamente.

## Demonstração do Flow Automação
Abaixo está uma captura de tela do Flow Automação em funcionamento:
![Dashboard do FlowAutomation](screenshots/dashboard.png)

## Como executar o Flow Automação
1) Clone o repositório
    git clone URL_DO_REPOSITORIO
2) Entre na pasta do projeto
    cd flowautomation
3) Crie e ative um ambiente virtual
4) Instale as seguintes dependências
    pip install -r requirements.txt
5) Execute a aplicação
    uvicorn app.main:app --reload
6) Acesse a documentação interativa da API
    http://127.0.0.1:8000/docs

## Possíveis melhorias futuras para explorar
Aprimorar os critérios para classificar os documentos, implementando regras, por exemplo;
Ampliar os padrões de extração das informações;
Desenvolver uma interface que facilite a utilização do sistema.

Projeto desenvolvido como parte do meu aprendizado em desenvolvimento de software com foco em automação e aplicação prática da linguagem Python.