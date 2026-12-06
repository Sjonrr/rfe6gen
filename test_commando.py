def make_commando(commando):
    length = len(commando) + 2
    message = "#" + chr(length) + commando
    return message.encode('latin_1')

print(list(make_commando("r")))
print(list(make_commando("Cq")))
#print(make_commando("r"))
#print(make_commando("Cq"))
