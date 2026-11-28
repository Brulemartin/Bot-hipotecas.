# ==========================================
#  BOT CUOTA HIPOTECA
#  Un bot sencillo que te hace 3 preguntas
#  y te dice cuánto pagarás al mes.
# ==========================================

# 1) El bot saluda
print("¡Hola! Soy tu bot de hipotecas 🏠")
print("Te haré 3 preguntas y te diré tu cuota mensual.")
print()

# 2) El bot pregunta y guarda tus respuestas
#    input() = espera a que escribas algo
#    float() = convierte el texto en un número
importe = float(input("¿Cuánto dinero pides prestado? (ej: 200000): "))
interes = float(input("¿Qué interés anual tiene? (ej: 3.2): "))
anios = int(input("¿A cuántos años? (ej: 30): "))

# 3) Preparamos los datos para la fórmula
meses = anios * 12               # años pasados a meses
interes_mes = interes / 100 / 12   # interés anual pasado a mensual

# 4) La fórmula de la cuota (la que usan los bancos)
cuota = importe * interes_mes / (1 - (1 + interes_mes) ** -meses)

# 5) Calculamos lo que pagas en total y en intereses
total = cuota * meses
intereses = total - importe

# 6) El bot te da la respuesta
#    :.2f = mostrar el número con 2 decimales
print()
print(f"Tu cuota mensual es: {cuota:.2f} €")
print(f"En total pagarás:    {total:.2f} €")
print(f"De eso, intereses:   {intereses:.2f} €")
print()
print("¡Gracias por usar el bot! 👋")
