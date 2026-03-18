import sqlite3

db = sqlite3.connect('banco.db') # Conexão com o banco de dados SQLite
cursor = db.cursor() # Conexão com o banco de dados SQLite

# Criar a tabela de tarefas, caso ela não exista
cursor.execute("""CREATE TABLE IF NOT EXISTS task(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT NOT NULL,
               status TEXT NOT NULL
               )""")
# Função para adicionar uma nova tarefa
def add_task(name: str):
    if name == '':
        print("Por favor, insira uma tarefa válida!")
    else:
        try:
            cursor.execute(f"INSERT INTO task (name, status) VALUES ('{name}', 'PENDENTE')")
            db.commit() # Salva as alterações no banco de dados
        except Exception as e:
            print(f"Erro ao adicionar tarefa: {e}")
        finally:
            print('Task Adicionada com sucesso')

# Função para consultar todas as tarefas
def consult_task():
    cursor.execute("SELECT id, name, status FROM task ")
    uni_task = cursor.fetchall()
    return uni_task

# Função para consultar o status de uma tarefa específica
def consult_especific_task(id):
    cursor.execute(f"SELECT name, status FROM task WHERE id = {id}")
    uni_task = cursor.fetchall()
    for result in uni_task:
         name, status = result
    #     print(f'{name} -> {status}')
    return status

# Função para deletar uma tarefa específica
def delete_task(id):
    cursor.execute(f"DELETE FROM task WHERE id = {id}")
    db.commit()
    print("Task deletada com sucesso!")

# Função para atualizar o status de uma tarefa específica
def update_task(id):
    status = 'FINALIZADA' if consult_especific_task(id) == 'PENDENTE' else 'PENDENTE'
    cursor.execute(f"UPDATE task SET status = '{status}' WHERE id = {id}")
    db.commit()
    print("Task alterada com sucesso!")


#Exemplo de uso das funções

#add_task('Academia','', 'PENDENTE')
#consult_task(2)
#delete_task(2)
#update_task(2,'Finalizada')
#print(consult_especific_task(11))

