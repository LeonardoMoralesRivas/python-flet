import flet as ft

def main(page: ft.Page):
    page.title = "Mi App"
    page.add(ft.ElevatedButton("Click me"))

ft.app(target=main)