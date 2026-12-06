import json
import os
from datetime import date, datetime, timedelta

# Os arquivos JSON ficam na mesma pasta do script (funciona independente da pasta aberta no VS Code)
PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_LIVROS = os.path.join(PASTA, "livros.json")
ARQUIVO_EMPRESTIMOS = os.path.join(PASTA, "emprestimos.json")

FORMATO_DATA = "%d/%m/%Y"  # datas salvas como texto: 06/12/2026


# ---------- ARQUIVO ----------
def carregar(arquivo):
    try:
        with open(arquivo, "r", encoding="utf-8") as f:
            dados = json.load(f)
    except FileNotFoundError:
        return []  # primeira execução: ainda não existe arquivo
    except json.JSONDecodeError:
        dados = None  # arquivo corrompido

    if type(dados) != list:
        # Guarda uma cópia do arquivo com problema para não perder os dados antigos
        print("Arquivo", os.path.basename(arquivo), "com problema. Cópia salva como .bak, começando vazio.")
        try:
            os.replace(arquivo, arquivo + ".bak")
        except OSError:
            print("Não foi possível criar a cópia de segurança.")
        return []
    return dados


def salvar(arquivo, dados):
    try:
        with open(arquivo, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=4)
        return True
    except OSError:
        print("Erro ao salvar o arquivo!")
        return False


# ---------- VALIDAÇÃO ----------
def ler_texto(mensagem):
    while True:
        texto = input(mensagem).strip()
        if texto != "":
            return texto
        print("Campo obrigatório.")


def ler_inteiro(mensagem, minimo, maximo):
    while True:
        try:
            numero = int(input(mensagem))
        except ValueError:
            print("Digite um número inteiro válido.")
            continue
        if minimo <= numero <= maximo:
            return numero
        print(f"Digite um número entre {minimo} e {maximo}.")


# ---------- BUSCA ----------
def buscar(livros, codigo):
    for livro in livros:
        if livro["codigo"] == codigo:
            return livro
    return None


def buscar_emprestimo(emprestimos, codigo):
    for emprestimo in emprestimos:
        if emprestimo["codigo_livro"] == codigo:
            return emprestimo
    return None


# ---------- EXIBIÇÃO ----------
def mostrar_livro(livro):
    print(f"{livro['codigo']} - {livro['titulo']} - {livro['autor']} - {livro['ano']}")


def esta_atrasado(emprestimo):
    try:
        devolucao = datetime.strptime(emprestimo["devolucao"], FORMATO_DATA).date()
    except ValueError:
        return False  # data inválida no arquivo: não marca como atrasado
    return date.today() > devolucao


# ---------- LIVROS ----------
def cadastrar(livros):
    codigo = ler_inteiro("Código: ", 1, 99999)
    if buscar(livros, codigo) is not None:
        print("Já existe um livro com esse código.")
        return
    livro = {
        "codigo": codigo,
        "titulo": ler_texto("Título: "),
        "autor": ler_texto("Autor: "),
        "ano": ler_inteiro("Ano: ", 1, date.today().year),
    }
    livros.append(livro)
    if salvar(ARQUIVO_LIVROS, livros):
        print("Livro cadastrado!")


def listar(livros):
    if len(livros) == 0:
        print("Nenhum livro cadastrado.")
        return
    for livro in livros:
        mostrar_livro(livro)


def consultar(livros, emprestimos):
    codigo = ler_inteiro("Código do livro: ", 1, 99999)
    livro = buscar(livros, codigo)
    if livro is None:
        print("Livro não encontrado.")
        return
    mostrar_livro(livro)
    emprestimo = buscar_emprestimo(emprestimos, codigo)
    if emprestimo is None:
        print("Situação: disponível")
    else:
        print(f"Situação: emprestado para {emprestimo['leitor']} até {emprestimo['devolucao']}")


def alterar(livros):
    codigo = ler_inteiro("Código do livro: ", 1, 99999)
    livro = buscar(livros, codigo)
    if livro is None:
        print("Livro não encontrado.")
        return
    livro["titulo"] = ler_texto("Novo título: ")
    livro["autor"] = ler_texto("Novo autor: ")
    livro["ano"] = ler_inteiro("Novo ano: ", 1, date.today().year)
    if salvar(ARQUIVO_LIVROS, livros):
        print("Livro alterado!")


def excluir(livros, emprestimos):
    codigo = ler_inteiro("Código do livro: ", 1, 99999)
    livro = buscar(livros, codigo)
    if livro is None:
        print("Livro não encontrado.")
        return
    if buscar_emprestimo(emprestimos, codigo) is not None:
        print("Não é possível excluir: o livro está emprestado.")
        return
    livros.remove(livro)
    if salvar(ARQUIVO_LIVROS, livros):
        print("Livro excluído!")


# ---------- EMPRÉSTIMOS ----------
def emprestar(livros, emprestimos):
    codigo = ler_inteiro("Código do livro: ", 1, 99999)
    if buscar(livros, codigo) is None:
        print("Livro não encontrado.")
        return
    if buscar_emprestimo(emprestimos, codigo) is not None:
        print("Esse livro já está emprestado.")
        return
    leitor = ler_texto("Nome do leitor: ")
    prazo = ler_inteiro("Prazo em dias (1 a 30): ", 1, 30)

    hoje = date.today()
    devolucao = hoje + timedelta(days=prazo)
    emprestimo = {
        "codigo_livro": codigo,
        "leitor": leitor,
        "retirada": hoje.strftime(FORMATO_DATA),
        "devolucao": devolucao.strftime(FORMATO_DATA),
    }
    emprestimos.append(emprestimo)
    if salvar(ARQUIVO_EMPRESTIMOS, emprestimos):
        print(f"Empréstimo registrado! Devolver até {emprestimo['devolucao']}.")


def devolver(emprestimos):
    codigo = ler_inteiro("Código do livro: ", 1, 99999)
    emprestimo = buscar_emprestimo(emprestimos, codigo)
    if emprestimo is None:
        print("Esse livro não está emprestado.")
        return
    if esta_atrasado(emprestimo):
        print(f"Atenção: devolução com atraso (prazo era {emprestimo['devolucao']}).")
    emprestimos.remove(emprestimo)
    if salvar(ARQUIVO_EMPRESTIMOS, emprestimos):
        print("Devolução registrada!")


def listar_emprestimos(livros, emprestimos):
    if len(emprestimos) == 0:
        print("Nenhum empréstimo ativo.")
        return
    for emprestimo in emprestimos:
        livro = buscar(livros, emprestimo["codigo_livro"])
        if livro is None:
            titulo = "(livro não encontrado)"
        else:
            titulo = livro["titulo"]

        if esta_atrasado(emprestimo):
            situacao = "ATRASADO"
        else:
            situacao = "no prazo"

        print(f"{emprestimo['codigo_livro']} - {titulo} | Leitor: {emprestimo['leitor']} | "
              f"Retirada: {emprestimo['retirada']} | Devolução: {emprestimo['devolucao']} | {situacao}")


# ---------- PROGRAMA PRINCIPAL ----------
def main():
    livros = carregar(ARQUIVO_LIVROS)
    emprestimos = carregar(ARQUIVO_EMPRESTIMOS)
    try:
        while True:
            print("\n========== BIBLIOTECA ==========")
            print("1 - Cadastrar livro")
            print("2 - Listar livros")
            print("3 - Consultar livro")
            print("4 - Alterar livro")
            print("5 - Excluir livro")
            print("6 - Emprestar livro")
            print("7 - Devolver livro")
            print("8 - Listar empréstimos")
            print("0 - Sair")
            print("================================")
            opcao = input("Escolha uma opção: ").strip()

            if opcao == "1":
                cadastrar(livros)
            elif opcao == "2":
                listar(livros)
            elif opcao == "3":
                consultar(livros, emprestimos)
            elif opcao == "4":
                alterar(livros)
            elif opcao == "5":
                excluir(livros, emprestimos)
            elif opcao == "6":
                emprestar(livros, emprestimos)
            elif opcao == "7":
                devolver(emprestimos)
            elif opcao == "8":
                listar_emprestimos(livros, emprestimos)
            elif opcao == "0":
                print("Até logo!")
                break
            else:
                print("Opção inválida.")
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C ou Ctrl+D: encerra sem mostrar erro na tela
        print("\nPrograma encerrado.")


if __name__ == "__main__":
    main()
