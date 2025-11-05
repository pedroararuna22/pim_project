# server.py
# Servidor TCP simples que gerencia alunos
# Agora com comandos em PORTUGUÊS

import socket
import threading
import json
import os
from algorithms import load_from_json, save_to_json, gerar_relatorio_csv

DATA_FILE = 'data_model.json'
HOST = '0.0.0.0'
PORT = 5000

lock = threading.Lock()

def ensure_data_file():
    if not os.path.exists(DATA_FILE):
        sample = [
            {"matricula":"2025001","nome":"Joao Silva","turma":"A1"},
            {"matricula":"2025002","nome":"Maria Souza","turma":"A1"}
        ]
        save_to_json(DATA_FILE, sample)

def handle_client(conn, addr):
    print(f"[+] Conexão de {addr}")
    conn.sendall(b"Bem-vindo ao servidor PIM.\nComandos:\nLISTAR\nADICIONAR {json}\nBUSCAR <matricula>\nRELATORIO\nSAIR\n\n")

    try:
        while True:
            data = conn.recv(4096)
            if not data:
                break

            line = data.decode('utf-8').strip()
            if not line:
                continue

            parts = line.split(' ', 1)
            cmd = parts[0].upper()
            arg = parts[1] if len(parts) > 1 else None

            if cmd == 'LISTAR':
                with lock:
                    alunos = load_from_json(DATA_FILE)
                conn.sendall((json.dumps(alunos, ensure_ascii=False) + "\n").encode('utf-8'))

            elif cmd == 'ADICIONAR' and arg:
                try:
                    aluno = json.loads(arg)
                    with lock:
                        alunos = load_from_json(DATA_FILE)
                        alunos.append(aluno)
                        save_to_json(DATA_FILE, alunos)
                    conn.sendall(b"OK: Aluno adicionado!\n")
                except Exception as e:
                    conn.sendall(f"Erro no JSON: {e}\n".encode('utf-8'))

            elif cmd == 'BUSCAR' and arg:
                with lock:
                    alunos = load_from_json(DATA_FILE)

                found = None
                for a in alunos:
                    if a.get('matricula') == arg:
                        found = a
                        break

                if found:
                    conn.sendall((json.dumps(found, ensure_ascii=False) + "\n").encode('utf-8'))
                else:
                    conn.sendall(b"Nao encontrado.\n")

            elif cmd == 'RELATORIO':
                with lock:
                    alunos = load_from_json(DATA_FILE)
                gerar_relatorio_csv(alunos, 'relatorio_server.csv')
                conn.sendall(b"Relatorio gerado: relatorio_server.csv\n")

            elif cmd == 'SAIR':
                conn.sendall(b"Ate logo!\n")
                break

            else:
                conn.sendall(b"Comando invalido.\n")

    except ConnectionResetError:
        print(f"[-] Conexao perdida: {addr}")

    finally:
        conn.close()
        print(f"[-] Conexao encerrada: {addr}")

def main():
    ensure_data_file()
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind((HOST, PORT))
    s.listen(5)
    print(f"Servidor escutando em {HOST}:{PORT}")

    try:
        while True:
            conn, addr = s.accept()
            t = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
            t.start()
    except KeyboardInterrupt:
        print("Servidor finalizando...")
    finally:
        s.close()

if __name__ == "__main__":
    main()
