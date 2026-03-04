def registrar_operacion(func):
    def wrapper(self, *args, **kwargs):
        resultado = func(self, *args, **kwargs)

        self._historial.append({
            "nombre": func.__name__,
            "args": args,
            "kwargs": kwargs,
            "resultado": resultado
        })

        return resultado
    return wrapper


class Calculadora:

    def __init__(self):
        self._historial = []

    # ========================
    # MÉTODOS
    # ========================

    @registrar_operacion
    def suma(self, *args):
        return sum(args)

    @registrar_operacion
    def resta(self, a, b):
        return a - b

    @registrar_operacion
    def multiplicacion(self, *args):
        resultado = 1
        for num in args:
            resultado *= num
        return resultado

    @registrar_operacion
    def division(self, a, b):
        return a / b

    @registrar_operacion
    def potencia(self, a, b):
        return a ** b

    @registrar_operacion
    def operacion_personalizada(self, *args):
        return sum(args)

    # ========================
    # GENERADOR BONITO
    # ========================

    def generar_operaciones(self):
        yield "Operaciones Registradas:"
        
        for op in self._historial:
            nombre = op["nombre"].capitalize()
            args = op["args"]
            resultado = op["resultado"]

            if nombre == "Resta":
                texto = f"{nombre}: {args[0]} - {args[1]} = {resultado}"
            elif nombre == "Division":
                texto = f"{nombre}: {args[0]} / {args[1]} = {resultado}"
            else:
                texto = f"{nombre}: {args} = {resultado}"

            yield texto

calc = Calculadora()

calc.suma(3, 5)
calc.resta(10, 3)
calc.multiplicacion(2, 4, 6)
calc.division(8, 2)
calc.potencia(2, 3)
calc.operacion_personalizada(1, 2, 3)

for linea in calc.generar_operaciones():
    print(linea)