import tkinter

def enviar_msg(email_input_janela):
    print(email_input_janela.get())
    print('Enviado email não tem para igor mateus')

#window
window = tkinter.Tk()
window.geometry('1200x800')
window.title("Tkinter Window")

label = tkinter.Label(
    text='Email: '
)
label.pack()

input_email = tkinter.Entry()
input_email.pack()

button_enviar = tkinter.Button(
    text='Enviar',
    command= lambda: enviar_msg(input_email)
)
button_enviar.pack()
# Event Loop
window.mainloop()