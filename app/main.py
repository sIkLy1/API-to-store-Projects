from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import get_connection

app = FastAPI(
    title="ExoApi",
    description="API para gerenciamento de projetos",
    version="1.0.0"
)


class Projeto(BaseModel):
    nome: str
    descricao: str
    status: str


@app.get("/")
def inicio():
    return {"mensagem": "ExoApi funcionando!"}


@app.get("/projetos")
def listar_projetos():
    conexao = get_connection()
    cursor = conexao.cursor()

    cursor.execute(
        "SELECT Id, Nome, Descricao, Status FROM Projetos"
    )

    projetos = cursor.fetchall()
    conexao.close()

    return [
        {
            "id": projeto[0],
            "nome": projeto[1],
            "descricao": projeto[2],
            "status": projeto[3]
        }
        for projeto in projetos
    ]


@app.get("/projetos/{projeto_id}")
def consultar_projeto(projeto_id: int):
    conexao = get_connection()
    cursor = conexao.cursor()

    cursor.execute(
        "SELECT Id, Nome, Descricao, Status FROM Projetos WHERE Id = ?",
        (projeto_id,)
    )

    projeto = cursor.fetchone()
    conexao.close()

    if not projeto:
        raise HTTPException(status_code=404, detail="Projeto não encontrado")

    return {
        "id": projeto[0],
        "nome": projeto[1],
        "descricao": projeto[2],
        "status": projeto[3]
    }


@app.post("/projetos", status_code=201)
def cadastrar_projeto(projeto: Projeto):
    conexao = get_connection()
    cursor = conexao.cursor()

    cursor.execute(
        "INSERT INTO Projetos (Nome, Descricao, Status) VALUES (?, ?, ?)",
        (projeto.nome, projeto.descricao, projeto.status)
    )

    conexao.commit()
    conexao.close()

    return {"mensagem": "Projeto cadastrado com sucesso!"}


@app.put("/projetos/{projeto_id}")
def atualizar_projeto(projeto_id: int, projeto: Projeto):
    conexao = get_connection()
    cursor = conexao.cursor()

    cursor.execute(
        "UPDATE Projetos SET Nome = ?, Descricao = ?, Status = ? WHERE Id = ?",
        (projeto.nome, projeto.descricao, projeto.status, projeto_id)
    )

    if cursor.rowcount == 0:
        conexao.close()
        raise HTTPException(status_code=404, detail="Projeto não encontrado")

    conexao.commit()
    conexao.close()

    return {"mensagem": "Projeto atualizado com sucesso!"}


@app.delete("/projetos/{projeto_id}")
def excluir_projeto(projeto_id: int):
    conexao = get_connection()
    cursor = conexao.cursor()

    cursor.execute("DELETE FROM Projetos WHERE Id = ?", (projeto_id,))

    if cursor.rowcount == 0:
        conexao.close()
        raise HTTPException(status_code=404, detail="Projeto não encontrado")

    conexao.commit()
    conexao.close()

    return {"mensagem": "Projeto excluído com sucesso!"}


