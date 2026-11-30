#Isaac Ramos
¿Qué hace el bloque try/except ValueError? ¿Qué pasaría si el usuario escribe “veinte” y quitamos ese bloque?
try: Intenta convertir la entrada de texto que escribe el usuario (por ejemplo, su edad) a un número entero usando int().
except ValueError: Si el usuario escribe algo que no se puede convertir a entero (como letras o palabras), Python captura la excepción ValueError en lugar de detener el programa y ejecuta un manejo alternativo, asigna un valor por defecto como el 0.

Diccionarios y funciones (los refranes)

4. ¿Por qué guardamos los refranes en un diccionario y no en una lista? ¿Qué ventaja tiene que el refrán sea la clave y el significado el valor?
Nos permite buscar el significado de forma instantanea y directa usando el texto del refran, sin tener que recorrer toda la coelccion uno por uno 
como ocurriria en una lista.

5. ¿Para qué sirven las funciones decir_refran() y decir_refran_especifico()? ¿En qué se diferencian?
Muestra un refrán sin que el usuario tenga que indicar cuál quiere.
Busca y muestra un refrán concreto que el usuario o el programa solicita explícitamente.

6. Si quisieras agregar un refrán de tu propia abuela, ¿qué línea tendrías que modificar? ¿Hay que cambiar algo más?
Se debe modificar la línea o bloque donde se define el diccionario de refranes (refranes = { ... }) y añadir una nueva pareja.

Decisiones (if / elif / else)
7. En el programa, ¿qué refrán recibe una persona de 18 años? ¿Y una de 17? Explica por qué.
Un adulto recibe el refran de "Uno pone y Dios dispone".
        decir_refran_especifico("Uno pone y Dios dispone
Los mas jovenes reciben el refran de("Haz el bien y no mires a quien.")

8. ¿Qué pasaría si cambiáramos el orden y pusiéramos primero if edad >= 18 y después elif edad >= 60? ¿Alguien recibiría alguna vez el refrán de “Agua que no has de beber”?
Si alguien tiene 18 años o más, incluyendo a una persona de 60, o 70 años), la primera condición (edad >= 18) ya se cumple como verdadera (True).
Entonces Python ejecutara ese primer bloque "Uno pone y Dios dispone.
Por ende no se llegara a evaluar el elif edad >= 60:

API y JSON (Parte 2)
9. ¿Qué convierte json.loads() y en qué se transforma? ¿Y json.dumps(), qué hace en dirección contraria?
json.loads() convierte una cadena de texto (o bytes) con formato JSON y la transforma en un objeto nativo de Python (deserialización).
json.dumps() hace lo contrario, toma un objeto de Python y lo transforma en una cadena de texto (str) con formato JSON.

10. Para obtener la ciudad del usuario, escribimos datos['address']['city']. ¿Por qué necesitamos dos pares de corchetes?
Se necesitan dos pares de corchetes porque la estructura es un diccionario anidado (un diccionario dentro de otro diccionario).
por ejemplo.
datos = {
    "name": "Isaac",
    "address": {          # <-- Primer nivel: datos['address']
        "city": "Peru", # <-- Segundo nivel: ['city']
        "zip": "0051"
    }
}

11. Hay tres tipos de error en esa parte (HTTPError, URLError y JSONDecodeError). ¿Cuál ocurriría si no tienes internet? ¿Y si el servidor responde con una página rota?

12. ¿Por qué es buena idea usar timeout=10 al hacer la petición?

Juego y reflexión general (Parte 3)
13. En el juego “Completa el refrán”, ¿cómo divide el programa el refrán en dos mitades? ¿Qué hacen split(), join() y //?

14. ¿Para qué sirve el bloque if __name__ == "__main__": al final del archivo?

15. Pregunta abierta: si tuvieras que agregar una cuarta parte al programa, ¿qué agregarías y qué conceptos nuevos necesitarías usar?
