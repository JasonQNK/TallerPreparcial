def crear_paciente(id,nombres,raza,edad,diagnostico,costo_servicio):
    paciente = {
        "id": id,
        "nombres": nombres,
        "raza": raza,
        "edad": edad,
        "diagnostico": diagnostico,
        "costo_servicio": costo_servicio
    }
    return paciente