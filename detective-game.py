#DETETIVE GAME
# -*- coding: utf-8 -*-
import time

#FUNÇÕES E FALAS

def digitar(texto, delay= 0.06, pular_linha= True):
    for letra in texto:
        print(letra, end='', flush=True)
        time.sleep(delay)
    if pular_linha:
        print()

estado= {
    'primeiro_contato_geraldo' : False,
    'primeiro_contato_jonas' : False,
    'primeiro_contato_lavinia' : False,
    "primeiro_contato_interrogatorio": False,
    'modo': 'menu_principal',
    '1_op_lavinia': False,
    '2_op_lavinia': False,
    '1_op_jonas': False,
    '2_op_jonas': False,
    '3_op_lavinia': False,
    'primeiro_contato_juditeepaulo': False,
    '1_op_juditeepaulo': False,
    '2_op_juditeepaulo': False,
    'primeiro_contato_vizinho': False,
    '1_op_vizinho': False,
    '3_op_juditeepaulo': False,
    '2_op_vizinho': False,
    'primeiro_contato_marcella': False,
    '1_op_marcella': False,
    '2_op_marcella': False,
    '1_op_geraldo': False,
    '3_op_jonas': False,
    'primeiro_contato_int_geraldo': False,
    '4_op_juditeepaulo': False,
    '5_op_juditeepaulo': False,
    '2_op_geraldo': False,
    'primeiro_contato_final': False

    


}

falas={
    'recepcao': "Bem-Vindo ao detetive game!",
    'introducao': "Você é um detetive de renome que foi convocado para assumir um caso de homicídio. A antiga responsável estagnou na investigação e optou pelo abandono do caso. ",
    'detalhes_do_caso': "O dono de joalheria Roberto mora no interior e estava a caminho de uma reunião de negócios na capital. Quando atravessou uma região de mata fechada, desapareceu e nunca mais foi visto. Roberto carregava uma maleta com joias da nova coleção de sua loja, que também desapareceram junto com o corpo. O que sobrou na área do crime foi o carro de Roberto, sem nenhuma mancha de sangue, arranhado ou amasso. A reunião era confidencial e apenas os mais próximos a vítima sabiam que ele estava a caminho, Roberto namora uma jovem atriz Lavínia e se encontra frequentemente com o melhor amigo Jonas, que é químico pesquisador. Marcelle forneceu algumas informações relevantes que conseguiu juntar, as quais podem ajudar com o caso. Detetive, voce deve descobrir o paradeiro do corpo e joias, bem como desvendar o culpado para que resolva este caso.  ",
    'geraldo_pc_jonas': "O Jonas é químico, pode ter apagado rastros de sequestro. Além de que era muito próximo da vítima e tenha interesse nas suas riquezas. Ser químico hoje é viver na rua, sabe disso né?",
    'apresentacao_geraldo': "Sou Geraldo! O faz-tudo da polícia, contate-me se precisar! :P",
    'geraldo_pc_lavinia': "A lavinia é atriz, pode ter manipulado alguém ou algo do tipo. Além de que é bem jovem e estava com o velhote rico. Quem sou eu para julgar né, mas seria interessante interrogá-la.",
    'pc_interrogatorio': "Os suspeitos estão retidos e podem ser interrogados a qualquer momento quantas vezes forem necessárias até que o culpado seja definido.",
    'apresentacao_lavinia': "Detetive, eu estou assustada. Não tenho relação com o desaparecimento, me deixe ir para casa!",
    '1_op_lavinia': "Não! Eu era a namorada dele! Roberto sempre me tratou com muito carinho e sempre comprava presentes para mim. Eu não precisaria matá-lo se quisesse algo!!",
    'apresentacao_jonas': "Não acredito que puderam fazer isto com meu amigo! Estou aqui para te ajudar no que precisar, detetive.",
    '1_op_jonas': "Sim. Ele me contou que sairia a trabalho neste dia faz um tempo. Inclusive quando descobri seu paradeiro fui o primeiro a refazer sua rota e consequentemente encontrei o carro vazio",
    '2_op_lavinia': "Pelo que eu saiba só o Jonas, porque Roberto o contou.",
    '2_op_jonas': "Lavínia, claro. E talvez os empregados da casa, eles sempre estão por perto enquanto estamos conversando.",
    '3_op_lavinia': "Empregados? Sim, tínhamos empregados, mas não se preocupe detetive, porque eles são completamente irrelevantes. Duvido muito que saibam algo sobre mim ou Roberto, inclusive os demiti depois do desaparecimento do meu namorado. Eles se chamam Judite e Paulo, não deve ser difícil encontrá-los pela cidade.",
    'apresentacao_juditeepaulo': "Somos empregados de Roberto fazem 8 anos, acompanhamos ele desde o último casamento até a nova casa com a nova namorada.",
    '1_op_juditeepaulo': "Viagem? A qual ele- desapareceu? Não-,...não sabíamos. Inclusive fomos pegos de surpresa também.",
    '2_op_juditeepaulo': "Lavinia? Não achamos que ela mataria Roberto pela fortuna não, já que sempre tem tudo o que quer só de pedir. Comportamento estranho dentro da casa, não. Mas do lado de fora havia um vizinho fofoqueiro que sempre está de olho, não é muito agradável para nós ter alguém sempre observando, mas talvez ele ajude você na investigação.",
    'apresentacao_vizinho': "YIPPEE! Nunca pensei que minhas habilidades investigativas ajudariam num crime real, obrigada pelo convite detetive!",
    '1_op_vizinho': "Suspeito? HMMMM, Lavinia estava no mundo dela como sempre, Roberto organizava com precisão suas joias e os empregados trocavam mais de cômodo que o normal. Digo, eles limpam todos os comodos diariamente, mas é como se quisesse alguma informação, inclusive, criei uma fanfic na minha cabeça uma vez que os dois foram pros fundos da casa ao mesmo tempo e ficaram pelo menos 5 minutos lá fora. Os dois nunca fazem isso, será que informaram algo a alguém? Ou apenas queriam privacidade??",
    '3_op_juditeepaulo': "Hm? Que? Nos fundos? A-a-apenas ajudamos um carteiro perdido a encontrar a floricultura.",
    '2_op_vizinho': "No dia? Nossa foi um babado! Do momento que Roberto saiu até a polícia entrar na casa Lavinia estava no sofá no celular, então ela não está envolvida no roubo, pelo menos não de forma direta. Enfim, o  estranho é que a polícia toda da cidade veio direto pra casa deles. Sei disso porque não demos muitos policiais e apenas uma detetive, a Marcella, e mesmo assim nenhum deles foi pra cena do crime procurar o desaparecido.",
    'apresentacao_marcella': "Ei, prazer conhece-lo detetive. Sou a antiga responsável pelo caso.",
    '1_op_marcella': "Larguei o caso porque tinha parentesco com a vítima, eu era ex-esposa de Roberto. Como sou a única detetive da cidade tiveram de chamar alguém de fora, foi mal.",
    '2_op_marcella': "Fui direto porque Geraldo mandou. Sei que o natural era todos irmos em busca do desaparecido primeiro, mas sinceramente a chance de prender Lavinia me fez obedecer as ordens e ir em busca dos suspeitos.",
    '4_op_lavinia': "Marcella? Nunca nos falamos diretamente, mas aquela mulher morria de inveja da minha relação com o ex-marido dela. Roberto me contou uma vez que terminou pois queria alguém mais presente na vida dele, já que os dois sempre trabalhavam demais. De qualquer forma, não me importa muito a relação deles. Mas é verdade que aquela maluca da Marcella apareceu para me prender pouco tempo depois do meu namorado sair.",
    'apresentacao_int_geraldo': "Sério? Me colocou no interrogatório? Eu sou funcionário da polícia!",
    '1_op_geraldo': "A vítima desapareceu numa área de mata fechada com um riacho violent bem próximo do local do acidente, acredito que o corpo foi jogado no riacho, então não adiantaria procurar pelo desaparecido. Ir atrás dos suspeitos é o mais eficiente. E realmente até agora não encontramos o corpo, o que indica que ele deve estar no oceano uma hora dessas. De qualquer maneira, quando cheguei lá não havia traços de dna do suspeito, violência, nadinha. Acredito que alguém adulterou a cena do crime e a pessoa mais capaz disso é Jonas, que foi quem ligou para mim de início. Pensei que o caso já houvesse sido resolvido com a informação que temos, detetive.",
    '4_op_jonas': "De visível, nada. Mas é impossível roubar joias sem deixar traços de dna, Geraldo não as identificou?",
    '3_op_jonas': "Lavínia? Acho ela nova demais para Roberto, sem falar que era uma sangue-suga do dinheiro dele. Não converso com ela, apenas nos cumprimentávamos quando eu ia visitá-lo.",
    '5_op_jonas': "Jonas? Até que era um bom amigo de Roberto, realmente parecia se importar. Não nos falávamos muito, apenas nos cumprimentávamos.",
    '4_op_juditeepaulo': "Jonas não parecia ter interesse nas riquezas, mas é verdade que sabia de todas as informações da vida pessoal de Roberto. A gente sabe disso porque... -hm... da última vez que ele foi visitá-lo a gente trabalhou muito :>",
    '5_op_juditeepaulo': "Crimes? Ta, -uhm, fomos nos fundos para compartilhar as informações para um funcionário da polícia, mas nunca nos contatamos pessoalmente. Naquele diamele nos deu dinheiro, por isso demoramos nos fundos, e disse que só iria pegar as joias, não queríamos perder nossos empregos!!!",
    '2_op_geraldo': "Eu? Não. Algum policial foi visto? Isso pode ajudar a resolver o caso de uma vez!",
    '3_op_marcella': "Na casa de Roberto? Não. Não tenho motivos para pisar naquela casa.",
    'apresentacao_final': "Quando já tiver provas o suficiente para ter certeza de seu culpado, determine-o aqui."

}

#MENU
def menu():
    print('Digite o que pretende acessar\n'
    '1- Informações relevantes\n'
    '2- Interrogatorios\n'
    '3- Conselho do Geraldo\n'
    '4- Definir Culpado'
    )
    return (input("> "))




#INTRODUÇÃO

digitar(falas['recepcao'])
digitar(falas['introducao'], delay=0.05)
digitar(falas['detalhes_do_caso'], delay=0.05)
menu()




#INFORMAÇÕES RELEVANTES
def inforelev():
    print('- Jonas: melhor amigo de Robert e químico pesquisador\n'
    '- Lavinia: namorada de Robert e atriz\n'
    '- Judite e Paulo: empregados\n'
    
    )





#Conselho do geraldo
def conselhogeraldo():
    if not estado['primeiro_contato_geraldo']:
        digitar(falas['apresentacao_geraldo'])
        estado['primeiro_contato_geraldo']= True
    
    elif not estado['primeiro_contato_jonas']:
        digitar(falas['geraldo_pc_jonas'])
        

    elif not estado['primeiro_contato_lavinia']:
        digitar(falas['geraldo_pc_lavinia'])
    


#INTERROGATORIO
def interrogatorio():
    if not estado['primeiro_contato_interrogatorio']:
        digitar(falas['pc_interrogatorio'])
        estado['primeiro_contato_interrogatorio']= True
        

    

def menu_interrogatorio():
    print('Digite o n° de quem pretende interrogar\n'
    '0- Retornar ao menu\n'
    '1- Jonas\n'
    '2- Lavinia'
    
    )
    if estado['3_op_lavinia']:
        print('3- Judite e Paulo')

    if estado['2_op_juditeepaulo']:
        print('4- Vizinho fofoqueiro')

    if estado['2_op_vizinho']:
        print('5- Marcella')

    if estado['2_op_marcella']:
        print('6- Geraldo')

    return (input("> "))



#LAVINIA
def lavinia():
    if not estado['primeiro_contato_lavinia']:
        digitar(falas['apresentacao_lavinia'])
        estado['primeiro_contato_lavinia']= True

def menu_lavinia():
    print('Digite o n° do que pretende fazer\n'
    '0- Retornar ao menu\n'
    '1- Perguntar se lavinia tinha interesse na riqueza de Roberto.'
    )
    if estado['1_op_lavinia']:
        print('2- Perguntar se alguém mais tinha conhecimento dessa viagem.')
    if estado['2_op_jonas'] and estado['2_op_lavinia']:
        print('3- Perguntar por que não falou que tinham empregados na casa? Eles sabiam da viagem?')
    if estado['2_op_marcella']:
        print('4- Perguntar a relação dela com Marcella?')
    if estado['3_op_jonas']:
        print('5- Qual sua relação com Jonas?')
    
    return (input("> "))


#JONAS
def jonas():
    if not estado['primeiro_contato_jonas']:
        digitar(falas['apresentacao_jonas'])
        estado['primeiro_contato_jonas']= True
    
    

def menu_jonas():
    print('Digite o n° do que pretende fazer\n'
    '0- Retornar ao menu\n'
    '1- Perguntar se jonas sabia o trajeto de Roberto.'
    )
    if estado['1_op_jonas']:
        print('2- Perguntar se alguém mais tinha conhecimento dessa viagem.')

    if estado['2_op_marcella']:
        print('3- Perguntar qual a relação dele com Lavinia')
        
    if estado['1_op_geraldo']:
        print('4- Perguntar se o carro tinha alguma marca que pudesse ajudar na identificação do suspeito.')

    
    return (input("> "))



#JUDITE E PAULO
def juditeepaulo():
    if not estado['primeiro_contato_juditeepaulo']:
        digitar(falas['apresentacao_juditeepaulo'])
        estado['primeiro_contato_juditeepaulo']= True

def menu_juditeepaulo():
    print('Digite o n° do que pretende fazer\n'
    '0- Retornar ao menu\n'
    '1- Perguntar se eles sabiam da viagem de Roberto.'
    )
    if estado['1_op_juditeepaulo']:
        print('2- Perguntar se havia algum comportamento estranho pela casa e se Lavínia mostrava interesse na fortuna de Roberto.')
    
    if estado['1_op_vizinho']:
        print('3- Perguntar por que foram para os fundos da casa dias antes do desaparecimento de Roberto.')
    
    if estado['2_op_vizinho']:
        print("4- Perguntar se Jonas apresentava ter interesse nas riquezas de Roberto")
    
    if estado['4_op_juditeepaulo']:
        print("Indicar que ocultar informações os faz culpados e perguntar novamente se não ocorreu nada na casa.")

    
    return (input("> "))

#VIZINHO FOFOQUEIRO
def vizinho():
    if not estado['primeiro_contato_vizinho']:
        digitar(falas['apresentacao_vizinho'])
        estado['primeiro_contato_vizinho']= True

def menu_vizinho():
    print('Digite o n° do que pretende fazer\n'
    '0- Retornar ao menu\n'
    '1- Perguntar se viu algo suspeito nesses últimos dias.'
    )
    if estado['1_op_vizinho']:
        print('2- Perguntar se viu algo suspeito no dia do desaparecimento.')
    

    
    return (input("> "))


#MARCELLA
def marcella():
    if not estado['primeiro_contato_marcella']:
        digitar(falas['apresentacao_marcella'])
        estado['primeiro_contato_marcella']= True

def menu_marcella():
    print('Digite o n° do que pretende fazer\n'
    '0- Retornar ao menu\n'
    '1- Perguntar por que largou o caso.\n'
    '2- Perguntar por que foi direto para casa de Roberto ao descobrir do crime.'
    )
    if estado['5_op_juditeepaulo']:
        (print('3- Perguntar se Marcella foi a casa de Roberto anstes do crime.'))
    
    return (input("> "))


#GERALDO
def geraldo():
    if not estado['primeiro_contato_int_geraldo']:
        digitar(falas['apresentacao_int_geraldo'])
        estado['primeiro_contato_int_geraldo']= True

def menu_geraldo():
    print('Digite o n° do que pretende fazer\n'
    '0- Retornar ao menu\n'
    '1- Perguntar por que mandou os policiais e Marcella para casa.'
    )
    if estado['5_op_juditeepaulo']:
        print('2- Você esteve na casa de Roberto antes do crime?')
    
    return (input("> "))

#FINAL
def final():
    if not estado['primeiro_contato_final']:
        digitar(falas['apresentacao_final'])
        estado['primeiro_contato_final']= True

def menu_final():
    print('Digite o n° do culpado\n'
          '0- Retornar ao menu\n'
          '1- Jonas\n'
          '2- Lavinia\n')
    if estado['3_op_lavinia']:
        print('3- Judite e Paulo')

    if estado['2_op_juditeepaulo']:
        print('4- Vizinho fofoqueiro')

    if estado['2_op_vizinho']:
        print('5- Marcella')

    if estado['2_op_marcella']:
        print('6- Geraldo')
    
    return (input("> "))
    
    



#DIRECIONAMENTO DAS OPCOES DO MENU
while True:
    if estado['modo']== 'menu_principal':
        retorno_menu = menu()
        

        if retorno_menu == "1":
            inforelev()

        elif retorno_menu=="2":
            interrogatorio()
            estado['modo']='menu_interrogatorio'

        elif retorno_menu == "3":
            conselhogeraldo()
        
        elif retorno_menu== '4':
            final()
            estado['modo']= 'menu_final'
    
    if estado['modo']== 'menu_interrogatorio':
        escolha= menu_interrogatorio()

        if escolha == '0':
            estado['modo']= 'menu_principal' 
            
        elif escolha == "1":
            jonas()
            estado['modo']= 'menu_jonas'

        elif escolha == "2":
            lavinia()
            estado['modo']= 'menu_lavinia'
        
        elif escolha == "3":
            juditeepaulo()
            estado['modo']= 'menu_juditeepaulo'
        
        elif escolha == "4":
            vizinho()
            estado['modo']= 'menu_vizinho'

        elif escolha == "5":
            marcella()
            estado['modo']= 'menu_marcella'
        
        elif escolha == "6":
            geraldo()
            estado['modo']= 'menu_geraldo'
        
    if estado['modo']== 'menu_lavinia':
        atitude= menu_lavinia()

        if atitude == '0':
            estado['modo']= 'menu_principal' 
            
        elif atitude == "1":
            digitar(falas['1_op_lavinia'])
            estado['1_op_lavinia']= True
           
        elif atitude == "2":
            digitar(falas['2_op_lavinia'])
            estado['2_op_lavinia']= True
        
        elif atitude == "3":
            digitar(falas['3_op_lavinia'])
            estado['3_op_lavinia']= True

        elif atitude == "4":
            digitar(falas['4_op_lavinia'])

        elif atitude == "5":
            digitar(falas['5_op_lavinia'])
            

    if estado['modo']== 'menu_jonas':
        atitude2= menu_jonas()

        if atitude2 == '0':
            estado['modo']= 'menu_principal' 
            
        elif atitude2 == "1":
            digitar(falas['1_op_jonas'])
            estado['1_op_jonas']=True
            
           
        elif atitude2 == "2":
            digitar(falas['2_op_jonas'])
            estado['2_op_jonas']=True

        elif atitude2 == "3":
            digitar(falas['3_op_jonas'])
            estado['3_op_jonas']=True
            

        elif atitude2 == "4":
            digitar(falas['4_op_jonas'])
            
        
    if estado['modo']== 'menu_juditeepaulo':
        atitude3= menu_juditeepaulo()

        if atitude3 == '0':
            estado['modo']= 'menu_principal' 
            
        elif atitude3 == "1":
            digitar(falas['1_op_juditeepaulo'])
            estado['1_op_juditeepaulo']=True
        
        elif atitude3 == "2":
            digitar(falas['2_op_juditeepaulo'])
            estado['2_op_juditeepaulo']=True
        
        elif atitude3 == "3":
            digitar(falas['3_op_juditeepaulo'])
            estado['3_op_juditeepaulo']=True

        elif atitude3 == "4":
            digitar(falas['4_op_juditeepaulo'])
            estado['4_op_juditeepaulo']=True

        elif atitude3 == '5':
            digitar(falas['5_op_juditeepaulo'])
            estado['5_op_juditeepaulo']=True
    
    if estado['modo']== 'menu_vizinho':
        atitude4= menu_vizinho()

        if atitude4=="0":
            estado['modo']= 'menu_principal'

        elif atitude4 == "1":
            digitar(falas['1_op_vizinho'])
            estado['1_op_vizinho']=True
        
        elif atitude4 == "2":
            digitar(falas['2_op_vizinho'])
            estado['2_op_vizinho']=True
        
    
    if estado['modo']== 'menu_marcella':
        atitude5= menu_marcella()

        if atitude5=="0":
            estado['modo']= 'menu_principal'

        elif atitude5 == "1":
            digitar(falas['1_op_marcella'])
            estado['1_op_marcella']=True
        
        elif atitude5 == "2":
            digitar(falas['2_op_marcella'])
            estado['2_op_marcella']=True

        elif atitude5 == "3":
            digitar(falas['3_op_marcella'])
            estado['3_op_marcella']=True


    if estado['modo']== 'menu_geraldo':
        atitude6= menu_geraldo()

        if atitude6=="0":
            estado['modo']= 'menu_principal'

        elif atitude6 == "1":
            digitar(falas['1_op_geraldo'])
            estado['1_op_geraldo']=True

        elif atitude6 == "2":
            digitar(falas['2_op_geraldo'])
            estado['2_op_geraldo']=True

    if estado['modo']== "menu_final":
        atitude7= menu_final()

        if atitude7== '0':
            estado['modo']= 'menu_principal'

        elif atitude7== "1":
            digitar("Resposta incorreta")

        elif atitude7== "2":
            digitar("Resposta incorreta")

        elif atitude7== "3":
            digitar("Resposta incorreta")

        elif atitude7== "4":
            digitar("Resposta incorreta")

        elif atitude7== "5":
            digitar("Resposta incorreta")

        elif atitude7== "6":
            digitar("Resposta correta, parabéns. Mas agora, como será que Geraldo executou o crime? Onde estão as joias? Boa sorte nas teorias, detetive!")
        

        



