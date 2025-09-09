# -*- coding: utf-8 -*-

class Pessoa:
    
    def __init__(self, nome, idade, peso, altura):
        self.nome = nome
        self.idade = idade
        self.peso = peso
        self.altura = altura

     
    def saudacao(self):
        return f"O usuário: {self.nome} tem {self.idade} anos de idade."

     
    def diagnostico_nutricional(self):
        
        if self.altura <= 0:
            print("Altura inválida. Não é possível calcular o IMC.")
            return

        imc = self.peso / (self.altura ** 2)
        
         
        if imc < 18.5:
            estado_nutricional = "Abaixo do peso"
        elif 18.5 <= imc <= 24.9:
            estado_nutricional = "Peso normal"
        elif 25.0 <= imc <= 29.9:
            estado_nutricional = "Sobrepeso"
        elif 30.0 <= imc <= 34.9:
            estado_nutricional = "Obesidade Grau I"
        elif 35.0 <= imc <= 39.9:
            estado_nutricional = "Obesidade Grau II"
        else: # IMC >= 40.0
            estado_nutricional = "Obesidade Grau III"
        print("Saída:")
        print(f"Usuário: {self.nome}")
        print(f"Idade: {self.idade} anos")
        print(f"IMC: {imc:.2f}")
        print(f"Estado Nutricional: {estado_nutricional}")

# --- Execução do Script ---
# Instanciando a classe Pessoa com os novos atributos de peso (em kg) e altura (em metros).
# Usaremos dados de exemplo: Ana, 25 anos, 65 kg e 1.70 m de altura.
pessoa1 = Pessoa("Ana", 25, 65, 1.70)

# Chamando o novo método para exibir o resultado.
pessoa1.diagnostico_nutricional()