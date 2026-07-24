def log_message(first,*details):
    pass
    print(f'{first}:', details)

log_message('info','user log-in','ip=192.xxx.x.x') 
log_message('error','database0','invalid')



sq=lambda nm:nm*nm
print(sq(10))

add = lambda a,b:a+b
print(add(10,20))

l1=[5,6,7,8,9]
print(l1)
sq=list(map(lambda nm:nm*nm, l1))
print(sq
)