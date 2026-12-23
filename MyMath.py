
# 1-i: algoritmo de heron para raiz quadrada
def algoritmo_heron(s, iteracoes=10):
    if s <= 0:
        raise ValueError("O número deve ser positivo!")
    estimativa = s  
    for _ in range(iteracoes):
        estimativa = 0.5 * (estimativa + s / estimativa)
    return estimativa

# 1-ii
def fatorial(n):
    resultado = 1
    for i in range(1, n + 1):
        resultado = resultado * i
    return resultado

def sin_taylor(x, n_termos=10):
    soma = 0.0
    for k in range(n_termos):
        sinal = (-1) ** k  # vai alternando + e -
        expoente = 2 * k + 1  # numeros impares
        termo = sinal * (x ** expoente / fatorial(expoente))
        soma = soma + termo
        return soma

def cos_taylor(x, n_termos=10):
    soma = 0.0
    for k in range(n_termos):
        sinal = (-1) ** k
        expoente = 2 * k
        termo = sinal * (x ** expoente) / fatorial(expoente)
        soma = soma + termo
    return soma

def tan_taylor(res_sin, res_cos):
    
    soma = 0.0
    soma = soma + (res_sin / res_cos)
    return soma

def cot_taylor(res_tan):
   
    soma = 0.0
    soma = soma + (1 / res_tan)
    return soma

def exp_taylor(x, n_termos=10):

    soma = 0.0
    for k in range(n_termos):
        termo = (x ** k) / fatorial(k)
        soma = soma + termo
        return soma
