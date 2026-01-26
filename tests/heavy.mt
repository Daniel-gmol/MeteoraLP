x: 100_000 .. num
y: 2.001e-10 .. dec

si x > y           -- Comentario de prueba!!!
    muestra("X es mayor a Y") 
aut si x < y 
    muestra("X es menor a Y")


a: "Hello" .. texto
b: "Worldd" .. texto

c: a + " " + b .. texto

long_A: len(a) .. num
long_B: len(b) .. num
long_C: len(c) .. num

cont: 0 .. num
meintras long_C >= 0 
    si c[long_C] = "o"
        cont = cont + 1
    
    muestra(c[long_C])
    long_C = long_C - 1

cuando cont
    1 -> muestra("1")
    2 -> muestra("2")
    3 -> muestra("3")
    secus
        por cada i en cont
            muestra(i)

si long_A < cont 
    muestra("Hello")
aut si long_B >= cont 
    muestra("World")
secus
    muestra("Hello World")

Modelo Usuario
    nombre: "" .. texto
    edad: 0 .. num

    Usuario(nombre: "", edad: 0) .. Usuario
        nombre = nombre
        edad = edad
         
Modelo Admin es Usuario
    permisos: [] .. [texto]

    Admin(nombre: "", edad: 0, permisos: []) .. Admin -- Esto se permite???
        nombre = nombre
        edad = edad
        permisos = permisos
    
haz
    muestra("Hello")
    si cont = 5
        para cada i en [1, 2, 3, 4]
            muestra(i)
    aut si cont = 6
        muestra("World")
    secus
        muestra("Hello World")
hasta x > y

-- Mucho codigo pesado

estado = verdadero
indice_inicio = 1
indice_final = 400

mientras estado
    indice_inicio = indice_inicio + 1
    indice_final = indice_final - 1
    si indice_inicio = indice_final
        estado = falso
    aut si indice_inicio > indice_final
        estado = falso
    secus
        estado = falso


funcion(a: num, b: num, c: num)
    -- Comentario de prueba!!! 
    resInit: (a + b + c)
    
    para cada i en [1, 2, 3, 4]
        muestra(i)

    haz
        muestra(resInit)
    hasta resInit > 10

num1: 1
num2: 2

init
si estado
    init -> funcion(num1, num2)

extra: funcion(num2, num1, 0)

res: init + extra 