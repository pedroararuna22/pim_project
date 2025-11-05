LEIA-ME - Sistema Acadêmico Colaborativo

Este documento explica como utilizar todas as partes do sistema desenvolvido em Python e C.

==========================================
RECURSOS DO SISTEMA
==========================================
✔ Interface gráfica (Tkinter) para visualização de alunos, notas, média e aprovação
✔ Cadastro de alunos em C (menu por console)
✔ Servidor em Python (Cliente-Servidor)
✔ Cliente para enviar comandos em rede
✔ Algoritmos de busca, ordenação e relatórios
✔ Armazenamento em JSON e CSV

==========================================
REQUISITOS
==========================================
- Python 3.8+
- Tkinter instalado
- GCC (MinGW) para compilar o programa em C
- VS Code recomendado

==========================================
EXECUTANDO A INTERFACE GRÁFICA (Python)
==========================================
1. Abra o terminal no VS Code
2. Acesse a pasta python:
   cd python
3. Ative o ambiente virtual:
   .\venv\Scripts\activate
4. Execute:
   python interface_alunos.py

==========================================
EXECUTANDO O SERVIDOR (COMANDOS EM PORTUGUÊS)
==========================================
No terminal do VS Code:
   cd python
   .\venv\Scripts\activate
   python server.py

==========================================
EXECUTANDO O CLIENTE
==========================================
Abra outro terminal no VS Code:
   cd python
   .\venv\Scripts\activate
   python client.py 127.0.0.1 5000

==========================================
COMANDOS DISPONÍVEIS NO CLIENTE
==========================================

LISTAR
  Mostra todos os alunos cadastrados no servidor.

ADICIONAR {"matricula":"2025001","nome":"Exemplo","turma":"A1"}
  Adiciona um novo aluno (formato JSON).

BUSCAR 2025001
  Busca um aluno pela matrícula.

RELATORIO
  Gera um arquivo relatorio_server.csv com estatísticas.

SAIR
  Encerra a conexão com o servidor.

==========================================
EXECUTANDO O PROGRAMA EM C
==========================================
1. No terminal do VS Code:
   cd c

2. Compile o programa:
   gcc -o cadastro.exe cadastro.c

3. Execute:
   cadastro.exe

O menu permitirá:
- Cadastrar alunos
- Listar alunos
- Buscar por matrícula
- Excluir (marcar como inativo)

Os dados são armazenados em:
students.txt

==========================================
ARQUIVOS IMPORTANTES
==========================================
python/alunos.json           (dados para interface Tkinter)
python/data_model.json       (dados do servidor)
python/relatorio_server.csv  (gerado pelo comando RELATORIO)
c/students.txt               (gerado pelo programa em C)

==========================================
ORDEM SUGERIDA PARA APRESENTAÇÃO
==========================================
1. Mostrar repositório no GitHub
2. Executar cadastro em C
3. Mostrar arquivo students.txt
4. Rodar servidor e cliente
5. Enviar comandos LISTAR, BUSCAR, RELATORIO
6. Abrir relatorio_server.csv
7. Rodar interface Tkinter mostrando médias

==========================================
BENEFÍCIOS
==========================================
- Redução de papel (sustentabilidade)
- Agilidade acadêmica
- Multiusuário via rede
- Armazenamento digital e seguro
- Automatização de relatórios

==========================================
AUTOR
==========================================
Pedro Araruna
