from classes.vila import Vilas

from eventos import evento_vila_inical, evento_festival_da_neve, evento_pesca_vila, evento_sombra




           
# Vilas
vila5_finalverdadeiro = Vilas(None, None, None, None, None)
vila4_destruida = Vilas("Aldeia Destruida", "Aldeia que foi destruida", bossnecessario=4 , proximavila=1, eventos = [evento_sombra]) 
vila3_gelada = Vilas("Vila da Neve", "Uma humilde vila conhecida por usa temperatura gelada", bossnecessario=3, proximavila=vila4_destruida, eventos = [evento_festival_da_neve])
vila2_pescadores = Vilas("Porto Azul", "Vila de pescadores à beira do lago", bossnecessario=2, proximavila=vila3_gelada, eventos = [evento_pesca_vila])
vila_inicial = Vilas("Vila do vale verde", "Uma vila pacífica no bosque", bossnecessario=1, proximavila=vila2_pescadores, eventos = [evento_vila_inical])
Vila_atual = vila_inicial


