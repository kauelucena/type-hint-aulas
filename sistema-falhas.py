from typing import Protocol, runtime_checkable

@runtime_checkable
class Voador(Protocol):
    def voar(self) ->None:
        ...
        
class Pato:
    def voar(self) ->None:
        print('Pato voando pelos ares !')

class Cachorro:
    def latir(self) -> None:
        print("o cachorro esta latindo loucamente !")


def fazer_voar(animal: object) ->None:
    if isinstance(animal, Voador):
        print("[SISTEMA] Permissao concedida com sucesso !")
        animal.voar()
    else:
        print("[sistema] bloquado: este animal nao pode voar !!!")

if __name__ =="__main__":
    meu_pato = Pato()
    meu_cachorro = Cachorro()
    
    fazer_voar(meu_pato)
    fazer_voar(meu_cachorro)
