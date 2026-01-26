si x > y           -- Comentario de prueba!!!
  muestra("Hello") 
aut si x < y 
  muestra("Hello")
aut si x <= y 
  muestra("Hello")
aut si x >= y 
  muestra("Hello")
aut si x = y 
  muestra("What ")
aut si x != y 
  muestra("What ")

si j ∧ k
  muestra("Not hello")
aut si j && k
  muestra("Not hello")
aut si j yy k
  muestra("Not hello")


si j ∨ k
  muestra("Not hello")
aut si j || k
  muestra("Not hello")
aut si j oo k
  muestra("Not hello")

si no j
  muestra("Not hello")
secus
  muestra("Not hello")


cuando j
  1-> muestra("Not hello")
  2-> muestra("Not hello")

-- Loops

mientras x < y
  imprime(5 + 5)

por cada x en [1, 2, 3, 4]
  muestra(x)


haz 
  entrada(5 + 5)
hasta x > y && no a || b