
class Turma:
    
    def __init__(self):
        self.__nomedaTurma = None
        self.__alunos = []  # Array/Lista que armazena lista de alunos
        
    def setNomeDaTurma(self, nomedaturma):
        self.__nomedaTurma = nomedaturma
        
    def getNomedaTurma(self):
        return self.__nomedaTurma
    
    
    def adicionarAluno(self, aluno):
        
        if aluno not in self.__alunos:
            self.__alunos.append(aluno) 
         
            
    def listarAlunos(self):
        
        print(f"Alunos da turma ==> {self.__nomedaTurma}:")
        for a in self.__alunos:
            print(f" - {a.getNome()}; {a.getMatricula()}")  
            
          
        