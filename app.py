#Importando a biblioteca customtkinter e as funções do arquivo main.py
import customtkinter as ctk
from main import *



# Configurações iniciais da janela
app = ctk.CTk(fg_color='#111827')
app.geometry("500x600")
app.title("2doList")
app.resizable(False,False)

# Função para adicionar uma nova tarefa
def new_item(task):
    if task == '':
        result_label.configure(text='Por favor, insira uma tarefa válida!')
    else:
        add_task(task)
        input.delete(0, 'end')
        show_tasks()

# Função para deletar uma tarefa específica
def task_deleted(id):
    delete_task(id)
    show_tasks()


# Função para atualizar o status de uma tarefa específica
def task_updated(id):
    update_task(id)
    show_tasks()

# Função para mostrar as tarefas na interface gráfica
def show_tasks():
    for widget in view_tasks.winfo_children(): # Limpa a lista de tarefas antes de mostrar as atualizadas
        widget.destroy()
    indc = 1
    for id, name, status in consult_task():
        # Cria um frame para cada tarefa
        label_frame = ctk.CTkFrame(view_tasks, fg_color='transparent')
        label_frame.pack(fill='x', padx=5, pady=5)
        
        
        task_label = ctk.CTkLabel(label_frame, text=f'{indc}. {name}', width=270, font=('Arial', 16, 'bold'),  anchor='w').pack(side='left', pady=5)
        indc += 1

        status_task = ctk.CTkCheckBox(label_frame  ,command=lambda id=id: task_updated(id), text='', width=30)
        status_task.pack(side='left')

        status_task.select() if status == 'FINALIZADA' else status_task.deselect()
        button_delete = ctk.CTkButton(label_frame, command= lambda: task_deleted(id),text=f'Delete', width=80, fg_color='#FACC15').pack(side='left')


label = ctk.CTkLabel(app, text='Your 2do List!',font=('Arial', 16, 'bold')).pack(padx=10, pady=10)

# Frame para entrada de nova tarefa
input_frame = ctk.CTkFrame(app, fg_color='transparent')
input_frame.pack()
input = ctk.CTkEntry(input_frame, width=200)
input.pack(side='left', padx=10, pady=10)
button_add = ctk.CTkButton(input_frame,command=lambda:new_item(input.get()), text='+', width=30, height=30, fg_color='#FACC15')
button_add.pack(side='left')

# Label para mostrar mensagens de erro ou sucesso
result_label = ctk.CTkLabel(app, text='', text_color='red')
result_label.pack( pady=4)

# Frame para mostrar as tarefas
view_tasks= ctk.CTkScrollableFrame(app,width=400, height=350, fg_color="grey")
view_tasks.pack(padx=10, pady=10)
show_tasks()


# Inicia a aplicação
app.mainloop()