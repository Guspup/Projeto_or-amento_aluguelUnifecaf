from .cli import CLI

def main():
    """Ponto de entrada da aplicação."""
    try:
        app = CLI()
        app.run()
    except KeyboardInterrupt:
        print("\nPrograma encerrado pelo usuário.")
    except Exception as e:
        print(f"\nErro inesperado: {e}")

if __name__ == "__main__":
    main()
