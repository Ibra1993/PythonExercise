
class Aluno:
    
    def __init__(self):
        
        self.__nome = None
        self._matricula = None
        self.__turmas = [] # Array/Lista que armazena lista de turmas
        
    def setNome(self, nome):
        self.__nome = nome
        
    def setMatricula(self, matricula):
        self.__matricula = matricula
        
    def getNome(self):
        return self.__nome
    
    def getMatricula(self):
        return self.__matricula     
    
    def adicionarTurma(self, turma):
        
        if turma not in self.__turmas:
            self.__turmas.append(turma)     
            turma.adicionarAluno(self)    # vínculo bidirecional
            
    def listarTurmas(self):
        
        print(f"Turmas do aluno ===> {self.__nome}:")
        for t in self.__turmas:
            print(f" - {t.getNomedaTurma()}")    
                