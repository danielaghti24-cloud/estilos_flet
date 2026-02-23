import flet as ft

def main(page: ft.Page):
    page.title = "Flet - Estilos personalizados"
    page.window.min_width = 900
    page.window.min_height = 600
    page.window.center()

    # Estilo 1
    estilo_texto1 = ft.TextStyle(
        bgcolor="#f6e7af",
        color="#2856b3",
        weight=ft.FontWeight.BOLD,
        font_family="Arial",
        size=32
    )

    # Estilo 2
    estilo_texto2 = ft.TextStyle(
        bgcolor="#d1f7c4",
        color="#0f5132",
        weight=ft.FontWeight.W_700,
        font_family="Verdana",
        size=26
    )

    # Estilo 3
    estilo_texto3 = ft.TextStyle(
        bgcolor="#f8d7da",
        color="#842029",
        weight=ft.FontWeight.W_600,
        font_family="Courier New",
        size=24,
        italic=True
    )

    texto1 = ft.Text("Arriba", style=estilo_texto1)
    texto2 = ft.Text("Medio", style=estilo_texto2)
    texto3 = ft.Text("Abajo", style=estilo_texto3)

    page.add(
        ft.Column(
            [
                texto1,
                texto2,
                texto3
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=40
        )
    )

ft.app(target=main)
