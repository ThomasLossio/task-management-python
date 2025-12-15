tasks = []

def add_task(task_name):
  task = {"task": task_name, "done": False}
  tasks.append(task)
  print(f"Tarefa {task_name} foi adicionada com sucesso!")

def list_tasks():
  print("\nTarefas: ")
  for index, task in enumerate(tasks, start=1):
    status = "✅" if task["done"] else " "
    task_name = task["task"]
    print(f"[{index}] [{status}] {task_name}")

def update_task_name(task_index, new_task_name):
  task_index_adjusted = int(task_index) - 1
  if task_index_adjusted >= 0 and task_index_adjusted < len(tasks):
    old_task_name = tasks[task_index_adjusted]["task"] 
    tasks[task_index_adjusted]["task"] = new_task_name
    print(f"Tarefa {task_index} atualizada de '{old_task_name}' para '{new_task_name}' com sucesso!")
  else:
    print("Tarefa informada não foi encontrada.")

def mark_task_as_done(task_index):
  task_index_adjusted = int(task_index) - 1
  if task_index_adjusted >= 0 and task_index_adjusted < len(tasks):
    task_name = tasks[task_index_adjusted]["task"] 
    tasks[task_index_adjusted]["done"] = True
    print(f"Tarefa [{task_index}] {task_name} foi concluída com sucesso!")
  else:
    print("Tarefa informada não foi encontrada.")

def remove_task(task_index):
  task_index_adjusted = int(task_index) - 1
  if task_index_adjusted >= 0 and task_index_adjusted < len(tasks):
    task_name = tasks[task_index_adjusted]["task"] 
    tasks.remove(tasks[task_index_adjusted])
    print(f"Tarefa [{task_index}] {task_name} foi removida com sucesso!")
  else:
    print("Tarefa informada não foi encontrada.")


while True:
  print("\nMenu do Gerenciador de Lista de Tarefas:")
  print("[1] Adicionar Tarefa")
  print("[2] Listar Tarefas")
  print("[3] Editar Nome de Tarefa")
  print("[4] Concluir Tarefa")
  print("[5] Remover Tarefa")
  print('[0] Sair')

  choice = input("Informe o número do menu desejado: ")

  if choice == "1":
    task_name = input("Digite o nome da tarefa que deseja adicionar: ")
    add_task(task_name)

  elif choice == "2":
    list_tasks()

  elif choice == "3":
    list_tasks()
    index_task = input("Digite o número da tarefa que deseja alterar o nome: ")
    new_task_name = input("Digite o novo nome da tarefa: ")
    update_task_name(index_task, new_task_name)

  elif choice == "4":
    list_tasks()
    index_task = input("Digite o número da tarefa que deseja concluir: ")
    mark_task_as_done(index_task)

  elif choice == "5":
    list_tasks()
    index_task = input("Digite o número da tarefa que deseja remover: ")
    remove_task(index_task)

  elif choice == "0":
    break

  else:
    print('Opção inválida, verifique se a opção digitada está correta.')

print("Programa Finalizado")