# Sistema de Biblioteca

Atividade Avaliativa T2 – Linguagem de Programação I

Sistema em Python, executado pelo terminal, para gerenciar o acervo de livros de uma biblioteca e os empréstimos feitos aos leitores. Ele permite cadastrar, listar, consultar, alterar e excluir livros, além de registrar empréstimos e devoluções com as datas de retirada e de devolução. Todos os dados são salvos em arquivos JSON. Assim, os registros continuam disponíveis depois que o programa é fechado e aberto de novo.

## Integrantes

- Antonio da Silva dos Reis
- Isaac Camargo Severo
- Kaio Eduardo Camargo Severo
- Luiz Henrique Alves Benedito

## Funcionalidades

| Opção | Funcionalidade | Descrição |
|---|---|---|
| 1 | Cadastrar livro | Adiciona um livro com código, título, autor e ano. Não permite códigos repetidos. |
| 2 | Listar livros | Mostra todos os livros cadastrados. |
| 3 | Consultar livro | Busca um livro pelo código e mostra se ele está disponível ou emprestado. |
| 4 | Alterar livro | Localiza um livro pelo código e atualiza título, autor e ano. |
| 5 | Excluir livro | Remove um livro pelo código. Não permite excluir um livro que está emprestado. |
| 6 | Emprestar livro | Registra o nome do leitor e o prazo em dias. A data de retirada é a data atual e a data de devolução é calculada automaticamente. |
| 7 | Devolver livro | Encerra o empréstimo e avisa se a devolução está atrasada. |
| 8 | Listar empréstimos | Mostra os empréstimos ativos com leitor, datas e situação ("no prazo" ou "ATRASADO"). |
| 0 | Sair | Encerra o programa. |

Além disso, o sistema tem:

- **Persistência em arquivo.** Os livros são gravados em `livros.json` e os empréstimos em `emprestimos.json`. Os dois arquivos são lidos sempre que o programa inicia.
- **Tratamento de erros.** Usa `try`/`except` para:
  - arquivo inexistente (primeira execução);
  - arquivo JSON corrompido ou em formato errado. Nesse caso, o arquivo é guardado como cópia `.bak` antes de o sistema começar vazio, para que os dados antigos não sejam perdidos;
  - falha ao salvar. A mensagem de sucesso só aparece se o arquivo foi gravado;
  - data inválida no arquivo de empréstimos;
  - encerramento com Ctrl+C ou Ctrl+D, sem mostrar erro na tela.
- **Validação de entradas.** Campos de texto não podem ficar vazios. Campos numéricos aceitam apenas inteiros dentro de um intervalo:

  | Campo | Intervalo aceito |
  |---|---|
  | Código | de 1 a 99999 |
  | Ano | de 1 até o ano atual |
  | Prazo do empréstimo | de 1 a 30 dias |

  Quando a entrada é inválida, o programa pede o valor de novo em vez de encerrar.
- **Regras de consistência.** Não é possível:
  - emprestar um livro inexistente ou que já está emprestado;
  - excluir um livro emprestado.

## Requisitos

- Python 3.8 ou superior
- Nenhuma biblioteca externa. São usados só os módulos `json`, `os` e `datetime`, que já vêm com o Python.

## Como executar

1. Clone o repositório:

   ```bash
   git clone https://github.com/KaioSevero/t2_algoritmo.git
   cd t2_algoritmo
   ```

2. Execute o programa:

   ```bash
   python biblioteca.py
   ```

   No Windows, se o comando `python` não funcionar, use `py biblioteca.py`.

3. Digite o número da opção desejada no menu.

**No VS Code:** abra a pasta do projeto (File → Open Folder), abra o `biblioteca.py` e clique em ▶ (Run Python File). Se aparecer "Restricted Mode", confie na pasta para liberar a execução.

## Estrutura do projeto

```
t2_algoritmo/
├── biblioteca.py       # código-fonte do sistema
├── livros.json         # dados dos livros (criado automaticamente)
├── emprestimos.json    # dados dos empréstimos (criado automaticamente)
└── README.md           # este arquivo
```

Os arquivos JSON são salvos na mesma pasta do `biblioteca.py`, não importa de qual pasta o programa seja executado. Se eles não existirem, o sistema começa com as listas vazias e cria os arquivos no primeiro registro.

Exemplo de `livros.json`:

```json
[
    {
        "codigo": 1,
        "titulo": "Dom Casmurro",
        "autor": "Machado de Assis",
        "ano": 1899
    }
]
```

Exemplo de `emprestimos.json`:

```json
[
    {
        "codigo_livro": 1,
        "leitor": "João Silva",
        "retirada": "06/12/2026",
        "devolucao": "13/12/2026"
    }
]
```

As datas são salvas como texto no formato `dd/mm/aaaa`, porque o JSON não guarda datas diretamente. O programa converte o texto de volta para data com `datetime.strptime` quando precisa verificar se um empréstimo está atrasado.

## Organização do código

| Seção | Funções | Responsabilidade |
|---|---|---|
| Arquivo | `carregar`, `salvar` | Leitura e escrita dos arquivos JSON |
| Validação | `ler_texto`, `ler_inteiro` | Entrada de dados com validação |
| Busca | `buscar`, `buscar_emprestimo` | Localiza um livro ou um empréstimo pelo código |
| Exibição | `mostrar_livro`, `esta_atrasado` | Mostra os dados de um livro e verifica atraso |
| Livros | `cadastrar`, `listar`, `consultar`, `alterar`, `excluir` | Operações com os livros |
| Empréstimos | `emprestar`, `devolver`, `listar_emprestimos` | Operações com os empréstimos |
| Principal | `main` | Menu e laço principal |

Os livros e os empréstimos ficam em memória como **listas de dicionários**. Cada dicionário representa um livro ou um empréstimo. O empréstimo se liga ao livro pelo campo `codigo_livro`.

## Divisão do trabalho

O desenvolvimento foi feito em conjunto pelo grupo. Os commits foram enviados pela conta de um integrante, mas cada membro ficou responsável por uma parte do sistema:

| Integrante | Parte da apresentação | Funções no código |
|---|---|---|
| Antonio da Silva dos Reis | Apresentação geral do projeto e persistência em arquivos (JSON) | `carregar`, `salvar` |
| Luiz Henrique Alves Benedito | Validações e tratamento de erros | `ler_texto`, `ler_inteiro`, `try`/`except` do `main` |
| Kaio Eduardo Camargo Severo | Cadastro, listagem, consulta, alteração e exclusão de livros | `cadastrar`, `listar`, `consultar`, `alterar`, `excluir`, `buscar`, `mostrar_livro` |
| Isaac Camargo Severo | Empréstimos, devoluções e menu principal | `emprestar`, `devolver`, `listar_emprestimos`, `buscar_emprestimo`, `esta_atrasado`, `main` |
