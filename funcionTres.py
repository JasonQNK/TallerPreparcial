def clasificar_costo(costo):
    if costo <= 100000:
        return("El costo del servicio es bajo")
    elif costo >= 100000 and costo<350000:
        return("El costo del servicio es medio")
    elif costo >= 350000:
        return("El costo del servicio es alto")
    else:
        return("Costo invalido")