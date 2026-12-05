import json
import time
import cv2



class Pet:
    def __init__(self, nome, especie):
        self.nome = nome
        self.especie = especie 
        self.fome = 50
        self.felicidade = 50
        self.energia = 50
        self.nascimento = time.time()
        self.vida_maxima = 10
        self.ultimo_update = time.time()
        self.morte = False


    def alimentar(self):
        self.fome -= 10
        self.felicidade += 5
        self.fome = max(self.fome, 0)
        self.felicidade = min(self.felicidade, 100)
        print(f"{self.nome} comeu!")

    def dormir(self):
        self.energia += 30
        self.fome += 5
        self.energia = min(self.energia, 100) 
        self.fome= min(self.fome, 100) 
        print(f"{self.nome} dormiu!")

    def brincar(self):
        if self.energia <= 0:
            print(f"{self.nome} está cansado!")
            return
        
        self.felicidade+= 10 
        self.energia -= 10 
        self.fome += 10 
        self.felicidade = min(self.felicidade, 100) 
        self.energia= max(self.energia, 0)
        self.fome= min(self.fome, 100) 
        print(f"{self.nome} brincou!")

    def verificar_status(self):

        if self.morte:
            return False

        if self.calcular.idade() >= self.vida_maxima:
            print(f"{self.nome} morreu de velhice")
            self.morte = True

        if self.fome >= 100:
            print(f"{self.nome} morreu de fome!")
            return False
        if self.felicidade <= 0:
            print(f"{self.nome} morreu de tristeza!")
            return False
        if self.energia <= 0:
            print(f"{self.nome} morreu de cansaco!")
            return False

        return True

    def mostrar_status(self):

        print("----------STATUS----------")
        print(f"Nome: {self.nome}")
        print(f"Especie: {self.especie}")
        print(f"Fome: {self.fome}/100")
        print(f"Felicidade: {self.felicidade}/100")
        print(f"Energia: {self.energia}/100")
        print(f"Idade: {self.calcular_idade} // {self.vida_maxima}  minutos")
        print("---------------------------")
        print()



        if self.morte : 
            imagen = cv2.imread(f"./Recursos de aula - Aluno/{self.especie}_morto.png")
        elif self.calcular_idade() >= self.vida_maxima - 2:
            imagen = cv2.imread(f"./Recursos de aula - Aluno/{self.especie}_idoso.png")

        elif self.fome() >= 80:
            imagen = cv2.imread(f"./Recursos de aula - Aluno/{self.especie}_faminto.png")
        elif self.felicidade() <= 20:
            imagen = cv2.imread(f"./Recursos de aula - Aluno/{self.especie}_triste.png")
        else:
            imagen = cv2.imread(f"./Recursos de aula - Aluno/{self.especie}_normal.png")

        cv2.imshow (f"{self.nome} - status", imagen)
        cv2.waitkey(0)
        cv2.deestroyAllWindows()

    def calcular_idade(self):
        segundos_vividos =time.time() - self.nascimento
        minutos = int(segundos_vividos // 60)

        return minutos

    def passar_tempo(self):
        agora = time.time
        minutos = int((agora -self.ultimo_update) // 60)

        if minutos > 0:
            self.fome = min(self.fome + minutos * 5, 100)
            self.felicidade = max(self.felicidade - minutos * 3, 0)
            self.energia = max(self.energia - minutos * 2,0)

            self.ultimo_update = agora 


pet = Pet("tutu","reptil")

while True:

    print("=" * 30)
    print("PET VIRTUAL - PyPet!")
    print("=" * 30)

    print("1 - Alimentar")
    print("2 - Brincar")
    print("3 - Dormir")
    print("4 - Ver status")
    print("5 - Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        pet.alimentar()

    elif opcao == "2":
        pet.brincar()

    elif opcao == "3":
        pet.dormir()

    elif opcao == "4":
        pet.mostrar_status()

    elif opcao == "5":
        print("Até a proxima!")
        break


    if not pet.verificar_status():
        print("O Pet morreu :/")
        break





    
 










