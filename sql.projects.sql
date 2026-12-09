USE Chapter;
GO

CREATE TABLE dbo.Projetos (
    Id INT PRIMARY KEY IDENTITY(1,1),
    Nome VARCHAR(150) NOT NULL,
    Descricao VARCHAR(500),
    Status VARCHAR(50) NOT NULL
);
GO
INSERT INTO dbo.Projetos (Nome, Descricao, Status)
VALUES
('ExoApi', 'API para gerenciamento de projetos', 'Em andamento'),
('Sistema Web', 'Desenvolvimento de sistema web', 'Concluído');
GO