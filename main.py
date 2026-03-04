import flet as ft

def main(page: ft.Page):
    page.title = "Calculadora de Propinas"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    
    txt_monto = ft.TextField(
        label="Monto de cuenta",
        width=250,
        keyboard_type=ft.KeyboardType.NUMBER,
        value="100"
    )

    
    txt_porcentaje = ft.Text("5%")

    
    txt_propina = ft.Text("Propina: $0")
    txt_total = ft.Text("Total a pagar: $0")

    
    def calcular(e=None):
        try:
            monto = float(txt_monto.value)
            porcentaje = slider.value / 100

            propina = monto * porcentaje
            total = monto + propina

            txt_propina.value = f"Propina: ${propina:.2f}"
            txt_total.value = f"Total a pagar: ${total:.2f}"

            txt_porcentaje.value = f"{int(slider.value)}%"
        except:
            txt_propina.value = "Propina: $0"
            txt_total.value = "Total a pagar: $0"

        page.update()

    
    slider = ft.Slider(
        min=5,
        max=25,
        divisions=20,
        value=5,
        on_change=calcular
    )

    page.add(
        ft.Column(
            [
                ft.Text("Calculadora de Propinas", size=24, weight="bold"),
                txt_monto,
                slider,
                txt_porcentaje,
                txt_propina,
                txt_total,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )

    calcular()

ft.app(target=main)