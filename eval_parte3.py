acl_num = int(input("Ingrese el número de ACL IPv4: "))

if acl_num >= 1 and acl_num <= 99:
    print("ACL Estándar")
elif acl_num >= 100 and acl_num <= 199:
    print("ACL Extendida")
else:
    print("El número no corresponde a una ACL")
