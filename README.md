# 🤖 AutoManager - Projeto em Python

**Autor:** Lucas Cardoso Weidner  
**Copyright (c)** 2025 Lucas Cardoso Weidner. Todos os direitos reservados.

## 📘 Descrição
O AutoManager é um projeto em Python que realiza três tarefas comuns no dia a dia de empresas:
1. Lê planilhas de vendas em CSV.
2. Gera relatórios em PDF com gráficos e resumos.
3. Envia automaticamente o relatório por e-mail.

## ⚙️ Como usar
1. Crie um arquivo `.env` com as credenciais de e-mail:
   ```env
   EMAIL_REMETENTE=seuemail@gmail.com
   SENHA_EMAIL=sua_senha
   EMAIL_DESTINO=email@destino.com
   ```

2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

3. Adicione um arquivo `vendas.csv` com o seguinte formato:
   ```csv
   Produto,Valor
   Notebook,3500
   Mouse,80
   Teclado,120
   Monitor,900
   Mouse,100
   ```

4. Execute o projeto:
   ```bash
   python src/main.py
   ```

## 📄 Licença
Este projeto é de uso livre para fins educacionais e profissionais, desde que seja mantida a citação ao autor original.
