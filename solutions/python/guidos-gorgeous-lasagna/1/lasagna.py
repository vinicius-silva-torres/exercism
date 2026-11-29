


EXPECTED_BAKE_TIME = 40

print(EXPECTED_BAKE_TIME)

PREPARATION_TIME = 2

""" Tempo de preparo esperado e tempo de preparo por camada da lasanha """


def bake_time_remaining(elapsed_bake_time):

    """ tempo assando """
    
    roasting = EXPECTED_BAKE_TIME - elapsed_bake_time
    return roasting


def preparation_time_in_minutes(number_of_layers):

    """ tempo total na cozinha
    
    dependendo das camada pode ser maior que o tempo esperado """

    return number_of_layers * PREPARATION_TIME


def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):

    """ tempo total da receita 
    
        tempo de preparo das camadas + tempo assando

        = tempo para receita pronta
    
    """

    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time
     
    

    
 