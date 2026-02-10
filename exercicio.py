#  exericicio 1- Cadastro simples
#  crie uma classe aluno com atributos nome e idade
#  crie uma classe turma (ou cadastro) que guarda a lista de alunos.
#  transforme  cadastra() e listar() em métodos.
# o programa principal deve apenas criar o objeto e chamar os métodos.
# codigos sem POO:
# alunos = []
# def cadastrar():
#     nome = input("Nome: " )
#     idade = int(input("idade: "))
#     alunos.append({"Nome": nome, "idade": idade})
#     print(f"aluno cadastrado: {nome}")

# def listar():
#     for a in alunos:
#         print(f"{a['nome']} - {a['idade']} anos")

# while True:
#     op = input("1-Cadastrar 2-Listar 3-Sair: ")
#     if op == "1":
#         cadastrar()
#     elif op == "2":
#         listar()
#     elif op == "3":
#         break

#   classe aluno
class Aluno:
    def  __init__ (self, nome, idade):
        self.nome = nome
        self.idade = idade
#  classe turma (cadastro)
class Turma:
    def __init__ (self):
        self.alunos = []


    def cadastrar_aluno(self, nome, idade):
        novo_aluno = Aluno(nome, idade) # Cria a instância
        self.alunos.append(novo_aluno)
        print(f"aluno (nome) cadastrado!")
    
    def listar_alunos(self):
        print("\nAlunos da turma: ")
        for aluno in self.alunos:
            print(aluno.nome, "-", aluno.idade)

# programa principal
turma = Turma()
turma.cadastrar_aluno("jackelyne", 17)
turma.cadastrar_aluno("yasmin", 16)

turma.listar_alunos()