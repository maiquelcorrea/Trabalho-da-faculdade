# Microatividade 6: Descrever a utilização argumentos de funções no Python
def loginusuario(perfil):
    # aqui estou fazendo uma verificação simples do perfil do usuário
    # e exibindo uma mensagem personalizada com base no perfil
    # 'admin' tem acesso total, 'user' tem acesso limitado, outros são visitantes
    # o método lower() é usado para garantir que a comparação seja case-insensitive
    # ou seja, 'Admin', 'ADMIN', 'admin' serão tratados da mesma forma
    # isso melhora a usabilidade da função
    if perfil.lower() == 'admin':
        print('Olá, Administrador! Você tem acesso total ao sistema.')
    elif perfil.lower() == 'user':
        print('Olá, Usuário! Você tem acesso limitado ao sistema.')
    else:
        print('Olá, Visitante! Você tem acesso restrito ao sistema.')


loginusuario('ADMIN')

# fim do programa