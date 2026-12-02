 Projeto de Análise de Dados de Recursos Humanos (HR)

Identificação
  Aluno: Leandro Bastos da Luz
  Turma: Visualização de Dados e BI v4
  Base de dados: FreeSQL — esquema HR (Human Resources)

1. Objetivo
Analisar salários por departamento e cargo e observar a distribuição geográfica dos funcionários. O projeto utiliza SQL para extrair e relacionar os dados e Python para realizar a Análise Exploratória de Dados (EDA), calcular estatísticas e criar gráficos.

2. Tabelas utilizadas
 EMPLOYEES: funcionários, salários, cargos e departamentos.
 DEPARTMENTS: departamentos e localização associada.
 JOBS: títulos dos cargos e faixas salariais.
 LOCATIONS: cidades, estados e códigos dos países.
 COUNTRIES: países e códigos das regiões.
 REGIONS: regiões geográficas.

3. Consultas SQL
 Query 1 — Salários por Departamento e Cargo: Relaciona EMPLOYEES, DEPARTMENTS e JOBS com dois LEFT JOIN. Retorna funcionário, salário, data de contratação, departamento, cargo e limites salariais do cargo. Filtra salários informados com WHERE E.SALARY IS NOT NULL.

 Query 2 — Funcionários por Região e Localização: Relaciona EMPLOYEES, DEPARTMENTS, LOCATIONS, COUNTRIES e REGIONS com quatro LEFT JOIN. Retorna funcionário, salário, departamento, cidade, estado, país e região. Também filtra salários informados.

4. Estrutura
O projeto é organizado com pastas para scripts SQL (sql/), arquivos exportados (dados/), código-fonte Python (src/), gráficos gerados (graficos/), além de arquivos de configuração e documentação (README.md, requirements.txt, .gitignore). Os CSVs devem ser exportados do FreeSQL e salvos em dados/.

5. Tecnologias
FreeSQL, SQL, Python, Pandas, Matplotlib, Git e GitHub.

6. Como executar
Acesse o FreeSQL no esquema HR, execute as consultas e exporte os resultados como arquivos CSV para a pasta dados/. Em seguida, abra o projeto no VS Code, crie e ative um ambiente virtual Python, instale as dependências listadas no requirements.txt e execute o script de análise em src/analise.py.

7. Análise exploratória
O script apresenta quantidade de registros, média, mediana, mínimo e máximo dos salários; gera histograma e boxplot por departamento; resume salários por região; e identifica possíveis outliers pelo método do intervalo interquartil (IQR).

8. Principais resultados e insights
Nesta etapa são detalhados o total de funcionários analisados, as métricas salariais (média, mediana, menor e maior salário), os departamentos e regiões com maiores médias salariais, bem como a quantidade e o percentual de possíveis outliers. Os gráficos e estatísticas são interpretados para apontar padrões e diferenças observadas, considerando que um outlier pode representar uma remuneração legítima fora do padrão geral.

Minha opinião ⬇️

1. Objetivo

Analisar dados dos funcionários, identificando padrões salariais, cargos e departamentos.

2. Busca dos dados

Os dados foram obtidos no banco HR, pela plataforma FreeSQL, utilizando consultas SQL.

3. Tratamento dos dados

Os dados foram organizados em arquivos CSV e tratados com Python e Pandas.

4. Análise

Foram analisados salários, departamentos e regiões, utilizando cálculos estatísticos e gráficos.

5. Principais insights

A análise permite identificar diferenças salariais, padrões entre departamentos e possíveis valores fora do comum.


meu link - https://github.com/leandrobluz-boop/analise-dados-rh./edit/main/README.md
