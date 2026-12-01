# Sistema de Notificação — Padrão Strategy (Python)

Prova de concepção do trabalho de Análise e Projeto de Sistemas I (Unicatólica Quixadá).

Aluno: Emanuel Holanda de Araújo — Matrícula 2025010358 — Professor: Wagner Luiz Braga Bezerra

## Como executar
Requer Python 3.9+ (somente biblioteca padrão).

    python main.py
    python -m unittest discover -s testes -t . -v

## Estrutura
- `notificacoes/estrategias.py`: interface `EstrategiaEnvio` e canais `EmailStrategy`, `SmsStrategy`, `PushStrategy` (Strategy)
- `notificacoes/notificador.py`: `Notificador` (contexto)
- `notificacoes/modelos.py`: `Notificacao`, `ResultadoEnvio`, `RegistroEnvio`
- `main.py`: demonstração no console
