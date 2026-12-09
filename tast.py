def valid_pasword (password):
    if len(password) < 16 and len(password) > 6 :
        return True
    elif password in ['@#$']:return True
    else:
        return False

print(valid_pasword('135oijafea$f')) #try the password
print(valid_pasword('13oir31noaefapeo'))
print(valid_pasword('$123'))
