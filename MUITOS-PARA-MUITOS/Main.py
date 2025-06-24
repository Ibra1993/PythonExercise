
# main.py

from Aluno import Aluno
from Turma import Turma

def main():
    
    # Criar alunos
    aluno1 = Aluno()
    
    aluno1.setNome("Lara Carolina Brito")
    aluno1.setMatricula("2376")
    
    aluno2 = Aluno()
    
    aluno2.setNome("Ibra Có")
    aluno2.setMatricula("2018114567")
    
    aluno3 = Aluno()
    
    aluno3.setNome("Marciano Bifa Có")
    aluno3.setMatricula("34776")
    
    # Criar turmas
    turma1 = Turma()
    turma1.setNomeDaTurma("Matemática")
    
    turma2 = Turma()
    turma2.setNomeDaTurma("Biologia")
    # Adicionar alunos às turmas (bidirecionalmente)
    aluno1.adicionarTurma(turma1)
    aluno1.adicionarTurma(turma2)

    aluno2.adicionarTurma(turma1)

    aluno3.adicionarTurma(turma2)

    # Listar alunos de cada turma
    print("\n ======= Alunos da Turma - 1 ======\n\n")
    turma1.listarAlunos()
    
    print("\n ======= Alunos da Turma - 2 ======\n\n")
    turma2.listarAlunos()
    print()

    # Listar turmas de cada aluno
    print("\n ======= Aluno - 1 ======\n\n")
    aluno1.listarTurmas()
  
  
    print("\n ======= Aluno - 2 ======\n\n")
    aluno2.listarTurmas()
    
    
    print("\n ======= Aluno - 3 ======\n\n")
    aluno3.listarTurmas()

if __name__ == "__main__":
    main()
