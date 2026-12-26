tarefas = []

def criar_tarefa(titulo):
    if not titulo.strip():
        raise ValueError("título obrigatório")
    tarefa = {"id": len(tarefas) + 1, "titulo": titulo, "feita": False}
    tarefas.append(tarefa)
    return tarefa

if __name__ == "__main__":
    print(criar_tarefa("estudar Git"))
