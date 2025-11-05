# client.py
# Cliente para testar o servidor em PORTUGUÊS

import socket
import sys

def main():
    if len(sys.argv) < 3:
        print("Uso: python client.py <host> <porta>")
        return

    host = sys.argv[1]
    port = int(sys.argv[2])

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((host, port))

    banner = s.recv(4096).decode('utf-8')
    print(banner)

    try:
        while True:
            cmd = input("Comando> ")
            if not cmd:
                continue

            s.sendall((cmd + "\n").encode('utf-8'))
            resp = s.recv(8192)

            if not resp:
                print("Servidor encerrou a conexão.")
                break

            print(resp.decode('utf-8'))

            if cmd.strip().upper() == 'SAIR':
                break

    except KeyboardInterrupt:
        print("Encerrando cliente...")

    finally:
        s.close()

if __name__ == "__main__":
    main()
