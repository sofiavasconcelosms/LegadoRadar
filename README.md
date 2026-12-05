# LegadoRadar

**LegadoRadar** é uma ferramenta de apoio à identificação e análise de possíveis indicadores de dívida técnica em sistemas legados.

O projeto combina análise estática de código-fonte com Inteligência Artificial para identificar pontos que merecem investigação, explicar possíveis impactos e sugerir recomendações para manutenção e evolução do software.

## Objetivo

A ferramenta busca auxiliar desenvolvedores na identificação de características do código que podem representar problemas de manutenção, ajudando a compreender possíveis riscos e oportunidades de melhoria em sistemas legados.

É importante destacar que a presença de um indicador não significa, necessariamente, que existe dívida técnica. A confirmação depende da análise do contexto do sistema.

## Funcionalidades

- **Análise estática:** identifica indicadores no código-fonte Java, como TODO, FIXME, HACK, métodos extensos, excesso de parâmetros, arquivos grandes e linhas longas.
- **Classificação por prioridade de investigação:** organiza os indicadores em prioridades alta, média e baixa, conforme critérios definidos no analisador.
- **Análise com IA:** utiliza o Gemini para interpretar os indicadores, discutir possíveis impactos e apresentar recomendações.
- **Visualização dos resultados:** apresenta os indicadores encontrados em um painel interativo desenvolvido com Streamlit.
- **Entrada de código:** permite enviar um arquivo Java ou colar o código diretamente na aplicação.

## Tecnologias utilizadas

- Python
- Streamlit
- Google Gemini API
- Google GenAI SDK
- python-dotenv
- unittest

## Estrutura do projeto

```text
LegadoRadar/
├── app.py
├── analyzer.py
├── ai_analyzer.py
├── test_analyzer.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Como executar o projeto

### 1. Pré-requisitos

- Python instalado.
- Uma chave de API do Gemini, obtida pelo Google AI Studio.

### 2. Clonar o repositório

```bash
git clone https://github.com/sofiavasconcelosms/LegadoRadar.git
cd LegadoRadar
```

### 3. Criar e ativar o ambiente virtual

No Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 4. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 5. Configurar a chave da API

Crie um arquivo chamado `.env` na pasta principal do projeto e adicione:

```env
GEMINI_API_KEY=sua_chave_aqui
```

Substitua `sua_chave_aqui` pela sua chave de API do Gemini.

**Importante:** não compartilhe o arquivo `.env` nem envie sua chave para o GitHub.

### 6. Executar a aplicação

```bash
streamlit run app.py
```

A aplicação será aberta no navegador.

## Testes

O projeto possui testes automatizados para verificar o funcionamento do analisador estático.

Para executá-los:

```bash
python -m unittest test_analyzer.py -v
```

Os testes verificam, entre outros pontos, a identificação dos indicadores, os limites utilizados na classificação de prioridade e situações em que determinados padrões não devem ser identificados.

## Como funciona a análise

O LegadoRadar trabalha em duas etapas principais:

1. **Análise estática:** o código é examinado por regras e padrões definidos em Python, sem ser executado. Os indicadores encontrados são organizados e classificados por prioridade de investigação.
2. **Análise com Inteligência Artificial:** os indicadores e o código são enviados ao Gemini, que produz uma interpretação contextual, aponta possíveis impactos e sugere recomendações.

## Limitações

- A análise estática utiliza regras e expressões regulares, não sendo um parser completo da linguagem Java.
- A identificação de indicadores não confirma automaticamente a existência de dívida técnica.
- A classificação de prioridades é heurística e serve como orientação para investigação, não como medida definitiva de gravidade.
- A análise da IA depende do contexto fornecido e pode apresentar interpretações incompletas ou imprecisas.
- O código enviado para análise com IA é transmitido à API do Gemini. Portanto, não devem ser enviados códigos que contenham senhas, tokens ou informações confidenciais.

## Considerações finais

O LegadoRadar é uma prova de conceito acadêmica que demonstra como a combinação de análise estática e Inteligência Artificial pode apoiar a investigação de possíveis dívidas técnicas e contribuir para a manutenção e evolução de sistemas legados.