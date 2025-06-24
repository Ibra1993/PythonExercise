from Veiculo import Veiculo
from Carro import Carro

if __name__=='__main__':
    
    #v1 = Veiculo('GM', 'Cadillac Escalade')
    v1 = Veiculo()
    
    v1.setFabricante('Honda')
    v1.setModelo('Civic')
    v1.setRegistro('123ABC')


    v2 = Veiculo()
    v2.setFabricante('Toyota')
    v2.setModelo('Corolla')
    v2.setRegistro('456DEF')

    v3 = Veiculo()
    v3.setFabricante('Chevrolet')
    v3.setModelo('Onix')
    v3.setRegistro('789GHI')
    
    v4 = Veiculo()
    v4.setFabricante('Honda')
    v4.setModelo('Civic')
    v4.setRegistro('123ABC')
    
    carro1 = Carro()
    carro1.setFabricante("Hyunday")
    carro1.setModelo("ferbase")
    carro1.setRegistro("ABC123")
    carro1.setPais("Japão")

    carro2 = Carro()
    carro2.setFabricante("Ford")
    carro2.setModelo("Focus")
    carro2.setRegistro("XYZ789")
    carro2.setPais("Estados Unidos")
    
    
    v1.movimentar()
    v1.listarTodos()
    
    print("===== Herança carro =========\n")
    
    carro1.listarCarrosHeranca()
    
 
  
    

    
    
         