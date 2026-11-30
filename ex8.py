inventario = {
    "Teclado": 15,
    "Mouse": 30,
    "Monitor": 8
}

inventario["Headset"] = 12
inventario["Webcam"] = 5
inventario["Mouse"] = 25
inventario.pop("Webcam")

print("Estoque atual:")
for produto, quantidade in inventario.items():
    print(f"- {produto}: {quantidade} unidades")