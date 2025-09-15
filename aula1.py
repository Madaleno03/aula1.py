# sep = '-' => isso quer  dizer que os textos irao ser separados por "-", igual o exemplo abaixo
# sep e a abreviacao de "separacao"
print (1, 2, 3, 4, 5, sep = '-')
print('------------------------------------')

# type () => nesse exemplo abaixo usado para dizer qual de dado esta dentro do print
# tipos de dado => STRING,  INT, FLOAT ou BOOLEAN 
print (type("Herom")) 
print (type(100))
print (type(20.5))
print (type(10 == 10))
print('------------------------------------')

# Convertendo os tipos de dados ou seja, STRING para INT, INT para FLOAT, etc
print (int('1') + 1)       # converti a STRING '1' para INT e o resultado foi 2
print (str(1) + 'estudos') # converti o INT 1 para STRING e o resultado foi 1estudos
print (float(8) + 20)      # converti o INT 8 para  FLOAT e o resultado foi 28.0
print('------------------------------------')

# Criando variaveis 
nome  = 'Herom'
idade = 22
idade_maior = idade >= 18
print ('Nome: ', nome)
print ('Idade: ', idade)
print ('E maior de idade? ', idade_maior)
print('------------------------------------')

# Exercicio da aula 24 => criar variaveis e printar na tela
nome      = 'Herom'
sobrenome = 'Oliveira'
idade     = 22
ano_nascimento = 2025 - idade
maior_idade    = idade >= 18
altura    = 1.76
print ('Nome: ', nome)
print ('Sobrenome: ',  sobrenome) 
print ('Idade:  ', idade) 
print ('Ano de Nascimento: ', ano_nascimento) 
print ('Maior de idade? ', maior_idade) 
print ('Altura: ', altura) 


