import pygame
import random

pygame.init()
pygame.display.set_caption("Jogo Snake Python")
largura, altura = 800, 600
tela = pygame.display.set_mode((largura, altura))
relogio = pygame.time.Clock()

# cores 
preto = (0, 0, 0)
branco = (255, 255, 255)
vermelho = (255, 0, 0)
verde = (22, 102, 53)

# parametros da cobrinha
tamanho_bolinha = 25
velocidade_jogo = 14

def gerar_comida():
    comida_x = round(random.randrange(0, largura - tamanho_bolinha) / float(tamanho_bolinha)) * float(tamanho_bolinha)
    comida_y = round(random.randrange(0, altura - tamanho_bolinha) / float(tamanho_bolinha)) * float(tamanho_bolinha)
    return comida_x, comida_y

def desenhar_comida(tamanho, comida_x, comida_y):
    raio = tamanho // 2

    centro_x = comida_x + raio
    centro_y = comida_y + raio

    pygame.draw.circle(tela, vermelho, (centro_x, centro_y), raio)

def desenhar_cobrinha(tamanho, pixels):
    raio = tamanho // 2

    for pixel in pixels:
        centro_x = pixel[0] + raio
        centro_y = pixel[1] + raio

        pygame.draw.circle(tela, branco, (centro_x, centro_y), raio)

def desenhar_pontos(pontuacao):
    fonte = pygame.font.SysFont("Nuno", 45)
    texto = fonte.render(f"Pontos: {pontuacao}", True, preto)
    tela.blit(texto, [1, 1])

def selecionar_velocidade(tecla):
    if tecla == pygame.K_DOWN:
        velocidade_x = 0
        velocidade_y = tamanho_bolinha
    elif tecla == pygame.K_UP:
        velocidade_x = 0
        velocidade_y = -tamanho_bolinha
    elif tecla == pygame.K_RIGHT:
        velocidade_x = tamanho_bolinha
        velocidade_y = 0
    elif tecla == pygame.K_LEFT:
        velocidade_x = -tamanho_bolinha
        velocidade_y = 0
    return velocidade_x, velocidade_y

def rodar_jogo():
    fim_jogo = False

    x = largura / 2
    y = altura / 2

    velocidade_x = 0
    velocidade_y = 0

    tamanho_cobrinha = 1
    pixels = []

    comida_x, comida_y = gerar_comida()

    while not fim_jogo:
        tela.fill(verde)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                fim_jogo = True
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_DOWN and velocidade_y != -tamanho_bolinha:
                    velocidade_x, velocidade_y = selecionar_velocidade(evento.key)
                elif evento.key == pygame.K_UP and velocidade_y != tamanho_bolinha:
                    velocidade_x, velocidade_y = selecionar_velocidade(evento.key)
                elif evento.key == pygame.K_LEFT and velocidade_x != tamanho_bolinha:
                    velocidade_x, velocidade_y = selecionar_velocidade(evento.key)
                elif evento.key == pygame.K_RIGHT and velocidade_x != -tamanho_bolinha:
                    velocidade_x, velocidade_y = selecionar_velocidade(evento.key)

        # desenhar_comida
        desenhar_comida(tamanho_bolinha, comida_x, comida_y)

        # atualizar a posicao da cobra
        if x < 0 or x >= largura or y < 0 or y >= altura:
            fim_jogo = True

        x += velocidade_x
        y += velocidade_y

        # desenhar a cobra
        pixels.append([x, y])
        if len(pixels) > tamanho_cobrinha:
            del pixels[0]

        # se a cobrinha bateu no proprio corpo
        for pixel in pixels[:-1]:
            if pixel == [x, y]:
                fim_jogo = True

        desenhar_cobrinha(tamanho_bolinha, pixels)

        # desenhar_pontos
        desenhar_pontos(tamanho_cobrinha - 1)

        # atualizacao da tela
        pygame.display.update()

        # criar uma nova comida
        if x == comida_x and y == comida_y:
            tamanho_cobrinha += 1
            comida_x, comida_y = gerar_comida()

        relogio.tick(velocidade_jogo)


rodar_jogo()