# algorithms.py
# Funções de ordenação, busca e geração de relatório
# Uso: importar e chamar as funções no servidor ou em scripts

import json
import csv
from typing import List, Dict, Optional

# formato de aluno: {'matricula': '2025001', 'nome': 'Joao', 'turma': 'A1'}

def quick_sort(alunos: List[Dict], key: str = 'nome') -> List[Dict]:
    if len(alunos) <= 1:
        return alunos
    pivot = alunos[len(alunos)//2]
    left = [x for x in alunos if x[key] < pivot[key]]
    middle = [x for x in alunos if x[key] == pivot[key]]
    right = [x for x in alunos if x[key] > pivot[key]]
    return quick_sort(left, key) + middle + quick_sort(right, key)

def binary_search(alunos: List[Dict], matricula: str) -> Optional[Dict]:
    # alunos MUST be sorted by 'matricula'
    low, high = 0, len(alunos) - 1
    while low <= high:
        mid = (low + high) // 2
        if alunos[mid]['matricula'] == matricula:
            return alunos[mid]
        elif alunos[mid]['matricula'] < matricula:
            low = mid + 1
        else:
            high = mid - 1
    return None

def load_from_json(path: str) -> List[Dict]:
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_to_json(path: str, alunos: List[Dict]):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(alunos, f, ensure_ascii=False, indent=2)

def gerar_relatorio_csv(alunos: List[Dict], csv_path: str):
    # Gera relatório com contagem por turma e lista completa
    turmas = {}
    for a in alunos:
        t = a.get('turma', 'N/A')
        turmas[t] = turmas.get(t, 0) + 1
    with open(csv_path, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['Relatório de Alunos'])
        writer.writerow([])
        writer.writerow(['Turma', 'Quantidade'])
        for turma, qtd in turmas.items():
            writer.writerow([turma, qtd])
        writer.writerow([])
        writer.writerow(['Matrícula', 'Nome', 'Turma'])
        for a in alunos:
            writer.writerow([a.get('matricula',''), a.get('nome',''), a.get('turma','')])

# Exemplo rápido de uso:
if __name__ == "__main__":
    # executar como script para testar
    exemplo = [
        {'matricula': '2025003', 'nome': 'Ana', 'turma': 'A1'},
        {'matricula': '2025001', 'nome': 'Joao', 'turma': 'A2'},
        {'matricula': '2025002', 'nome': 'Maria', 'turma': 'A1'},
    ]
    sorted_by_name = quick_sort(exemplo, 'nome')
    print("Ordenado por nome:", [a['nome'] for a in sorted_by_name])
    sorted_by_mat = sorted(exemplo, key=lambda x: x['matricula'])
    print("Buscar matrícula 2025002 ->", binary_search(sorted_by_mat, '2025002'))
    gerar_relatorio_csv(exemplo, 'relatorio_alunos.csv')
    print("Relatório gerado: relatorio_alunos.csv")
