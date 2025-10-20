from datetime import datetime

class Data:
    def __init__(self, dia: int, mes: int, ano: int):
        self.dia = dia
        self.mes = mes
        self.ano = ano
        self._validar_data()

    def _validar_data(self):
        try:
            datetime(self.ano, self.mes, self.dia)
        except ValueError:
            raise ValueError("❌ Data inválida! Tente novamente.")

    def __str__(self):
        return f"{self.dia:02d}/{self.mes:02d}/{self.ano}"

# Loop automático
while True:
    print("\n=== Verificador de Datas ===")
    print("Digite 0 a qualquer momento para sair.")

    dia = input("Dia: ")
    if dia == "0":
        print("Programa encerrado.")
        break

    mes = input("Mês: ")
    if mes == "0":
        print("Programa encerrado.")
        break

    ano = input("Ano: ")
    if ano == "0":
        print("Programa encerrado.")
        break

    try:
        data = Data(int(dia), int(mes), int(ano))
        print(f"✅ Data válida: {data}")
    except ValueError as e:
        print(e)
