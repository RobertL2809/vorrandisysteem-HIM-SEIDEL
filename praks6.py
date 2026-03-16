import numpy as np

def g1(x):
    return (13-x[1]**2+4*x[2])/15 #x1 funktsioon, muuda vastavalt ülesandele
def g2(x):
    return (11+x[2]-x[0]**2)/10 #x2 funktsioon, muuda vastavalt ülesandele
def g3(x):
    return (22+x[1]**3)/25 #x3 funktsioon, muuda vastavalt ülesandele
def G(x):
    return [g1(x),g2(x),g3(x)] #G(x) funktsioon, mis koondab kõik g funktsioonid listi)

#teisendab listid numpy jadadeks ja rakendab vahele numpy.linalg paketis defineeritud normi
def infnorm(x,y):
    return np.linalg.norm(np.array(x)-np.array(y), ord=np.inf) 
    
def iter(x0,G,q,eps,maxit): #x0 on alglähend, G on iteratsioonifunktsioon, q on konvergentsi tegur, eps on tolerants ja maxit on maksimaalne iteratsioonide arv
    m = 0 #iteratsioonide loendur
    #your code
    x = list(x0) #teeme x0 listiks, et saaksime seda muuta
    while m < maxit: #kestab seni, kuni iteratsioonide arv on väiksem kui maxit
        m+=1
        x_uus = G(x)
        #peatamise tingimus
        viga = (q/(1-q))*infnorm(x_uus,x) #arvutame vea, kasutades juba uuendatud x väärtusi ja vana x väärtusi
        x = x_uus
        if viga < eps:
            break
    #your code ends
    return x,m
    
def seidel(x0,G,q,eps,maxit): #x0 on alglähend, G on iteratsioonifunktsioon, q on konvergentsi tegur, eps on tolerants ja maxit on maksimaalne iteratsioonide arv
    m = 0 #iteratsioonide loendur
    #your code
    x = list(x0) #teeme x0 listiks, et saaksime seda muuta
    while m < maxit: #kestab seni, kuni iteratsioonide arv on väiksem kui maxit
        m+=1
        x_vana = list(x) #salvestame vana x väärtuse, et saaksime hiljem võrrelda
        x[0] = g1(x) #arvutame uue x[0] väärtuse, kasutades vana x väärtusi
        x[1] = g2(x) #arvutame uue x[1] väärtuse, kasutades juba uuendatud x[0] ja vana x[2] väärtusi
        x[2] = g3(x) #arvutame uue x[2] väärtuse, kasutades juba uuendatud x[0] ja x[1] väärtusi
        #peatamise tingimus
        viga = (q/(1-q))*infnorm(x, x_vana) #arvutame vea, kasutades juba uuendatud x väärtusi ja vana x väärtusi
        if viga < eps:
            break
    #your code ends
    return x,m

x0 = [0.75,0.75,0.75] #alglähend, muuda vastavalt ülesandele
q = 7/15 #konvergentsi tegur, muuda vastavalt ülesandele
eps = 1e-5 #tolerants, muuda vastavalt ülesandele
maxit = 100 #maksimaalne iteratsioonide arv, muuda vastavalt ülesandele

l_iter, n_iter = iter(x0,G,q,eps,maxit) #kutsume iteratsioonifunktsiooni, et leida lahend ja iteratsioonide arv
l_seidel, n_seidel = seidel(x0,G,q,eps,maxit) #kutsume seidel funktsiooni, et leida lahend ja iteratsioonide arv
print(f"Iteratsioon: lahend = {l_iter}, iteratsioonide arv = {n_iter}")
print(f"Seidel: lahend = {l_seidel}, iteratsioonide arv = {n_seidel}")