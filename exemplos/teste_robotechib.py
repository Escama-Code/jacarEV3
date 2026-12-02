"""Script completo de teste do sistema jacarEV3 com o EV3 'robotechib'.

Uso:
    python exemplos/teste_robotechib.py            # Conecta no EV3 físico via Bluetooth
    python exemplos/teste_robotechib.py --simulado # Testa offline usando ConexaoFalsa
"""

import argparse
import time

from jacarev3 import RoboEV3
from jacarev3.erros import ErroJacare
from jacarev3.falso import ConexaoFalsa

NOME_ROBO = 'robotechib'
MAC_EV3 = '00:16:53:65:0b:38'  # 001653650b38


def testar_som_e_led(robo: RoboEV3) -> None:
    print('\n[1/5] Testando LEDs e som...')
    for cor in ('VERDE', 'LARANJA', 'VERMELHO', 'VERDE_PISCA'):
        print(f'  LED -> {cor}')
        robo.led(cor)
        time.sleep(0.4)

    print('  Apitando (440 Hz -> 880 Hz)...')
    robo.apitar(frequencia=440, duracao_ms=200, volume=2)
    time.sleep(0.1)
    robo.apitar(frequencia=880, duracao_ms=300, volume=2)
    robo.led('VERDE')


def testar_motores_individuais(robo: RoboEV3) -> None:
    print('\n[2/5] Testando motores individuais (B e C)...')
    for porta in ('B', 'C'):
        robo.zerar_graus_motor(porta)
        print(f'  Girando motor {porta} por 180 graus...')
        robo.girar_motor_graus(porta, graus=180, velocidade=35)
        robo.esperar_motor(porta, tempo_limite=5)
        graus = robo.ler_graus_motor(porta)
        print(f'  Encoder motor {porta}: {graus} graus')


def testar_base_motriz(robo: RoboEV3) -> None:
    print('\n[3/5] Testando base motriz (B = esquerda, C = direita)...')
    robo.definir_base('B', 'C')
    print('  Movendo para frente (360 graus)...')
    robo.mover_base_graus(velocidade=40, direcao=0, graus=360)
    time.sleep(0.3)
    print('  Girando no proprio eixo (180 graus)...')
    robo.mover_base_graus(velocidade=35, direcao=100, graus=180)
    robo.parar_base(frear=True)


def testar_leitura_sensores(robo: RoboEV3) -> None:
    print('\n[4/5] Lendo sensor infravermelho (porta 4, modo 0 = proximidade)...')
    try:
        valor = robo.ler_sensor(4, modo=0)
        print(f'  Infravermelho (porta 4): {valor}%')
    except ErroJacare as erro:
        print(f'  Infravermelho (porta 4): erro na leitura ({erro})')


def executar_teste(simulado: bool = False) -> None:
    print(f'=== Teste do sistema jacarEV3 | Robo: {NOME_ROBO} ({MAC_EV3}) ===')

    portas = {
        'B': 'motor_esquerda',
        'C': 'motor_direita',
        4: 'infravermelho',
    }

    if simulado:
        print('Modo SIMULADO ativo (ConexaoFalsa).')
        robo_ctx = RoboEV3(conexao=ConexaoFalsa(), base=('B', 'C'), portas=portas)
    else:
        print(f'Conectando via Bluetooth ao {NOME_ROBO} ({MAC_EV3})...')
        robo_ctx = RoboEV3(mac=MAC_EV3, base=('B', 'C'), portas=portas, timeout=10)

    try:
        with robo_ctx as robo:
            testar_som_e_led(robo)
            testar_motores_individuais(robo)
            testar_base_motriz(robo)
            testar_leitura_sensores(robo)

            print('\n[5/5] Finalizando com diagnostico rapido...')
            robo.led('VERDE')
            robo.apitar(frequencia=660, duracao_ms=250, volume=2)
            print(f'Teste completo com {NOME_ROBO} concluido com sucesso!')
    except ErroJacare as erro:
        print(f'\nErro de comunicacao com o EV3 {NOME_ROBO} ({MAC_EV3}): {erro}')
        raise


def main() -> None:
    parser = argparse.ArgumentParser(
        description=f'Teste completo do sistema jacarEV3 com o EV3 {NOME_ROBO}.'
    )
    parser.add_argument(
        '--simulado',
        action='store_true',
        help='Executa o teste sem hardware fisico usando ConexaoFalsa.',
    )
    args = parser.parse_args()
    executar_teste(simulado=args.simulado)


if __name__ == '__main__':
    main()
