class Menu:

    def title(self, text):

        print()

        print("=" * 60)

        print(text.center(60))

        print("=" * 60)

    def option(self, number, text):

        print(f"{number}. {text}")

    def pause(self):

        input("\nPresione ENTER para continuar...")

    def line(self):

        print("-" * 60)

    def clear(self):

        print("\n" * 50)
