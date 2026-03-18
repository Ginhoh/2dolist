# 📝 2doList - Aplicação de Gerenciamento de Tarefas

## 📌 Descrição do Projeto

**2doList** é uma aplicação de desktop moderna e intuitiva desenvolvida em **Python** para gerenciamento de tarefas pessoais. A aplicação combina uma interface gráfica responsiva com persistência de dados robusta, permitindo que usuários criem, visualizem, atualizem e deletem tarefas de forma simples e eficiente.

Este projeto demonstra o uso de tecnologias profissionais como **SQLite** para gerenciamento de banco de dados e **CustomTkinter** para desenvolvimento de interfaces gráficas modernas.

---

## 🎯 Características Principais

- ✅ **Criação de Tarefas**: Adicione novas tarefas com um simples clique
- ✅ **Gerenciamento de Status**: Marque tarefas como "Pendente" ou "Finalizada"
- ✅ **Exclusão de Tarefas**: Delete tarefas que não são mais necessárias
- ✅ **Interface Moderna**: Design elegante com tema escuro (Dark Mode)
- ✅ **Persistência de Dados**: Todos os dados são armazenados em banco de dados SQLite
- ✅ **Scroll Dinâmico**: Interface com scrollable frame para melhor experiência com múltiplas tarefas

---

## 🛠️ Tecnologias Utilizadas

### **CustomTkinter**
Framework moderno para desenvolvimento de interfaces gráficas (GUI) em Python. Oferece:
- Componentes visuais modernos (widgets customizados)
- Tema escuro nativo
- Suporte a cores e estilos personalizados
- Interface responsiva e intuitiva

### **SQLite**
Banco de dados leve e confiável. Utilizado para:
- Armazenar tarefas de forma persistente
- Gerenciar status das tarefas
- Garantir integridade dos dados
- Facilitar operações CRUD (Create, Read, Update, Delete)

### **Python 3.x**
Linguagem de programação robusta para lógica de negócio e integração entre componentes.

---

## 📂 Estrutura do Projeto

```
2doList/
│
├── app.py                 # Arquivo principal - Interface gráfica
├── main.py               # Arquivo de lógica e operações com banco de dados
├── banco.db        # Banco de dados SQLite (criado automaticamente)
└── README.md             # Este arquivo
```

### **app.py** - Interface Gráfica
Arquivo responsável pela criação e gerenciamento da interface do usuário utilizando **CustomTkinter**. Contém:

- Configuração da janela principal (500x600 pixels)
- Campo de entrada para novas tarefas
- Botão para adicionar tarefas
- Scroll frame para exibição dinâmica de tarefas
- Checkboxes para marcar status
- Botões para deletar tarefas
- Exibição de mensagens de feedback ao usuário

### **main.py** - Lógica e Banco de Dados
Arquivo responsável pela lógica de negócio e operações com **SQLite**. Contém as funções:

- `add_task(task)` - Adiciona nova tarefa ao banco de dados
- `consult_task()` - Consulta todas as tarefas do banco de dados
- `update_task(id)` - Atualiza o status de uma tarefa (Pendente ↔ Finalizada)
- `delete_task(id)` - Remove uma tarefa do banco de dados
- Inicialização automática do banco de dados e tabelas

---

## 🚀 Como Instalar e Executar

### **Pré-requisitos**
- Python 3.8 ou superior instalado
- pip (gerenciador de pacotes Python)

### **Passo 1: Clonar ou Baixar o Projeto**
```bash
git clone <URL-DO-REPOSITORIO>
cd 2doList
```

### **Passo 2: Instalar Dependências**
A aplicação requer o pacote **CustomTkinter**. Instale-o executando:

```bash
pip install customtkinter
```


### **Passo 3: Executar a Aplicação**
Execute o arquivo principal **app.py**:

```bash
python app.py
```

Ou no Windows:
```bash
python app.py
```

**Importante**: Na primeira execução, o arquivo `banco.db` será criado automaticamente no mesmo diretório. Não é necessário fazer nenhuma configuração manual de banco de dados.

---

## 📖 Como Usar a Aplicação

### **Adicionar uma Tarefa**
1. Digite o nome da tarefa no campo de entrada
2. Clique no botão `+` verde
3. A tarefa aparecerá na lista com status "Pendente"

### **Marcar Tarefa como Finalizada**
1. Clique no checkbox ao lado da tarefa desejada
2. O status será alternado entre "Pendente" e "Finalizada"

### **Deletar uma Tarefa**
1. Clique no botão `Delete` (amarelo) ao lado da tarefa
2. A tarefa será removida da lista e do banco de dados

### **Interface Visual**
- **Tema Escuro**: Background escuro (#111827) para melhor experiência
- **Botão Adicionar**: Botão amarelo (#FACC15) em destaque
- **Botão Deletar**: Botão amarelo (#FACC15) para fácil identificação
- **Scroll Dinâmico**: Deslize para ver todas as tarefas

---

## 💾 Gerenciamento de Dados

### **Banco de Dados**
O aplicativo utiliza **SQLite** para armazenar todos os dados. O banco de dados é armazenado em `banco.db`.

### **Estrutura da Tabela de Tarefas**
```sql
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    status TEXT DEFAULT 'PENDENTE'
)
```

### **Status das Tarefas**
- `PENDENTE` - Tarefa ainda não concluída
- `FINALIZADA` - Tarefa concluída

---

## 👨‍💻 Padrões de Código e Boas Práticas

Este projeto demonstra:

✔️ **Separação de Responsabilidades**: Lógica de banco de dados em `main.py` e interface em `app.py`

✔️ **CRUD Operations**: Implementação completa de Create, Read, Update e Delete

✔️ **Tratamento de Erros**: Validações como verificar se a tarefa não está vazia

✔️ **Persistência de Dados**: Uso de SQLite para manter dados entre execuções

✔️ **Interface Responsiva**: Atualização dinâmica da UI ao adicionar/remover tarefas

✔️ **User Experience**: Feedback visual ao usuário com mensagens e atualização da interface

---

## 🔄 Fluxo de Funcionamento

```
Usuário digita tarefa
         ↓
Clica em "+"
         ↓
new_item() valida entrada
         ↓
add_task() insere no banco SQLite
         ↓
show_tasks() limpa interface anterior
         ↓
consult_task() busca dados do banco
         ↓
Interface é preenchida com tarefas
         ↓
Usuário vê lista atualizada
```

---

## 🎓 Educacional e Portfólio

Este projeto é ideal para:

- **Aprender** sobre integração de SQLite com Python
- **Entender** o desenvolvimento de aplicações desktop com CustomTkinter
- **Praticar** conceitos de CRUD e gerenciamento de banco de dados
- **Portfolio**: Demonstrar conhecimento em desenvolvimento full-stack de desktop

---

## 📝 Exemplos de Código

### **Adicionar Tarefa**
```python
def new_item(task):
    if task == '':
        result_label.configure(text='Por favor, insira uma tarefa válida!')
    else:
        add_task(task)  # Chama função do main.py
        input.delete(0, 'end')
        show_tasks()    # Atualiza interface
```

### **Atualizar Status**
```python
def task_updated(id):
    update_task(id)  # Alterna status no banco de dados
    show_tasks()     # Atualiza interface
```

### **Limpar Interface Antes de Recarregar**
```python
def show_tasks():
    for widget in view_tasks.winfo_children():
        widget.destroy()  # Remove widgets antigos
    # Recarrega tarefas do banco
    for id, name, status in consult_task():
        # Cria nova interface
```

---

## 🐛 Troubleshooting

### **"ModuleNotFoundError: No module named 'customtkinter'"**
Solução: Instale CustomTkinter com `pip install customtkinter`

### **"Arquivo banco_dados.db não encontrado"**
Solução: Execute `app.py` - o arquivo será criado automaticamente

### **Tarefas não aparecem após adicionar**
Solução: Verifique se o arquivo `main.py` está no mesmo diretório e contém as funções de banco de dados corretas

---

## 📧 Contato e Suporte

Para dúvidas ou sugestões sobre o projeto, entre em contato com o desenvolvedor.

---

## 📜 Licença

Este projeto é fornecido como é, libre para uso educacional e comercial.

---

**Desenvolvido com ❤️ em Python**
