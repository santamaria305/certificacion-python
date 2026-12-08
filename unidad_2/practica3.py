def primer_perfil(numero_de_control,**datos):
    return{"numero_de_control":numero_de_control, **datos}
perfil=primer_perfil(25415082100410,nombre="maria", semestre="tercer", carrera="programacion")

print(perfil["numero_de_control"],perfil["nombre"],perfil["semestre"],perfil["carrera"])
perfil=primer_perfil(25415082,nombre="jesus", semestre="tercer", carrera="programacion")
print(perfil["numero_de_control"],perfil["nombre"],perfil["semestre"],perfil["carrera"])
