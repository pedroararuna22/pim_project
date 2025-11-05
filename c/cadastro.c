/* cadastro.c
   Programa simples de cadastro de alunos (Programação Estruturada em C)
   Compilar: gcc -o cadastro cadastro.c
*/

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FILENAME "students.txt"
#define MAX_LINE 512
#define MAX_NAME 100

typedef struct {
    char matricula[20];
    char nome[MAX_NAME];
    char turma[20];
    int ativo; // 1 = ativo, 0 = excluído
} Aluno;

void clear_stdin() {
    int c;
    while ((c = getchar()) != '\n' && c != EOF) {}
}

void add_aluno() {
    Aluno a;
    printf("Cadastrar novo aluno\n");
    printf("Matrícula: ");
    if (scanf("%19s", a.matricula) != 1) return;
    clear_stdin();
    printf("Nome: ");
    fgets(a.nome, MAX_NAME, stdin);
    if (a.nome[strlen(a.nome)-1] == '\n') a.nome[strlen(a.nome)-1] = '\0';
    printf("Turma: ");
    if (scanf("%19s", a.turma) != 1) return;
    a.ativo = 1;

    FILE *f = fopen(FILENAME, "a");
    if (!f) {
        perror("Erro ao abrir arquivo");
        return;
    }
    // salvar em formato CSV simples
    fprintf(f, "%s;%s;%s;%d\n", a.matricula, a.nome, a.turma, a.ativo);
    fclose(f);
    printf("Aluno cadastrado com sucesso.\n");
}

void listar_alunos() {
    FILE *f = fopen(FILENAME, "r");
    if (!f) {
        printf("Nenhum aluno cadastrado ainda.\n");
        return;
    }
    char line[MAX_LINE];
    printf("Lista de alunos:\n");
    while (fgets(line, sizeof(line), f)) {
        char *mat, *nome, *tur, *ativo_str;
        mat = strtok(line, ";");
        nome = strtok(NULL, ";");
        tur = strtok(NULL, ";");
        ativo_str = strtok(NULL, ";\n");
        if (!mat || !nome || !tur || !ativo_str) continue;
        int ativo = atoi(ativo_str);
        if (ativo) {
            printf("Matr: %s | Nome: %s | Turma: %s\n", mat, nome, tur);
        }
    }
    fclose(f);
}

void buscar_aluno() {
    char query[40];
    printf("Digite matrícula para buscar: ");
    if (scanf("%39s", query) != 1) return;
    FILE *f = fopen(FILENAME, "r");
    if (!f) { printf("Arquivo não existe.\n"); return; }
    char line[MAX_LINE];
    int found = 0;
    while (fgets(line, sizeof(line), f)) {
        char mat[20], nome[MAX_NAME], tur[20];
        int ativo;
        sscanf(line, "%19[^;];%99[^;];%19[^;];%d", mat, nome, tur, &ativo);
        if (strcmp(mat, query) == 0 && ativo) {
            printf("Encontrado: Matr: %s | Nome: %s | Turma: %s\n", mat, nome, tur);
            found = 1;
            break;
        }
    }
    if (!found) printf("Aluno não encontrado.\n");
    fclose(f);
}

void excluir_aluno() {
    char query[40];
    printf("Digite matrícula para excluir (marcar como inativo): ");
    if (scanf("%39s", query) != 1) return;
    FILE *f = fopen(FILENAME, "r");
    if (!f) { printf("Arquivo não existe.\n"); return; }
    FILE *tmp = fopen("students_tmp.txt", "w");
    char line[MAX_LINE];
    int changed = 0;
    while (fgets(line, sizeof(line), f)) {
        char mat[20], nome[MAX_NAME], tur[20];
        int ativo;
        sscanf(line, "%19[^;];%99[^;];%19[^;];%d", mat, nome, tur, &ativo);
        if (strcmp(mat, query) == 0 && ativo) {
            // marcar como inativo
            fprintf(tmp, "%s;%s;%s;%d\n", mat, nome, tur, 0);
            changed = 1;
        } else {
            // escrever igual
            fprintf(tmp, "%s", line);
        }
    }
    fclose(f);
    fclose(tmp);
    if (changed) {
        remove(FILENAME);
        rename("students_tmp.txt", FILENAME);
        printf("Aluno marcado como inativo.\n");
    } else {
        remove("students_tmp.txt");
        printf("Aluno não encontrado ou já inativo.\n");
    }
}

int main() {
    int opt;
    do {
        printf("\n=== Sistema de Cadastro (C) ===\n");
        printf("1 - Cadastrar aluno\n");
        printf("2 - Listar alunos\n");
        printf("3 - Buscar aluno por matrícula\n");
        printf("4 - Excluir (marcar) aluno\n");
        printf("0 - Sair\n");
        printf("Escolha: ");
        if (scanf("%d", &opt) != 1) break;
        clear_stdin();
        switch(opt) {
            case 1: add_aluno(); break;
            case 2: listar_alunos(); break;
            case 3: buscar_aluno(); break;
            case 4: excluir_aluno(); break;
            case 0: printf("Saindo...\n"); break;
            default: printf("Opção inválida.\n");
        }
    } while (opt != 0);
    return 0;
}