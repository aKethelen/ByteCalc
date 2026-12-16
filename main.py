"""Interface de terminal da ByteCalc."""

from conversor import UNIDADES, converter
from download import calcular_tempo, formatar_tempo
from validacoes import ler_numero, ler_unidade


def executar() -> None:
    print("=== ByteCalc | Bits, Bytes e Download ===")
    print("Unidades: " + ", ".join(UNIDADES))
    while True:
        print("\n1 - Converter unidades")
        print("2 - Calcular tempo de download")
        print("0 - Sair")
        opcao = input("Escolha: ").strip()
        if opcao == "0":
            print("Até mais!")
            break
        if opcao == "1":
            valor = ler_numero("Quantidade: ")
            origem = ler_unidade("Unidade de origem: ")
            destino = ler_unidade("Unidade de destino: ")
            resultado = converter(valor, origem, destino)
            print(f"Resultado: {resultado:,.6f} {destino}")
        elif opcao == "2":
            tamanho = ler_numero("Tamanho do arquivo: ")
            unidade = ler_unidade("Unidade do arquivo: ")
            velocidade = ler_numero("Velocidade da conexão (Mbps): ", positivo=True)
            segundos = calcular_tempo(tamanho, unidade, velocidade)
            print("Tempo teórico: " + formatar_tempo(segundos))
            print("Obs.: o tempo real pode ser maior devido à rede e ao servidor.")
        else:
            print("Opção inválida. Escolha 0, 1 ou 2.")


if __name__ == "__main__":
    try:
        executar()
    except (KeyboardInterrupt, EOFError):
        print("\nPrograma encerrado.")
