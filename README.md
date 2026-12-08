# Shark Capital · Desafio Safra Top Gestor 2026

App em **Python (Streamlit)** com a apresentação da **Shark Capital**, fundo multimercado macro simulado no Desafio Top Gestor Safra 2026.

> Projeto acadêmico e simulado. Não constitui oferta nem recomendação de compra ou venda de valores mobiliários. Resultados passados não garantem resultados futuros.

## Como rodar
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
O app abre em http://localhost:8501.

## Seções
Resultado · Tese e cenário · Carteira e risco · 3ª entrega (atribuição de performance) · Feedback da banca · BrasilAgro (série FY23–FY26 e mapa esquemático) · Fontes

## Estrutura
```
app.py                    app Streamlit
data/areas.csv            24 registros de áreas da BrasilAgro (categoria, hectares, raio, coordenadas, fonte)
data/brasil_borda.csv     contorno simplificado do Brasil (lon, lat)
assets/logo.jpg           logo e mascote
docs/                     apresentação em PPTX e PDF
requirements.txt
```

## Notas sobre o mapa
Coordenadas são referências municipais aproximadas e o tamanho dos pontos é esquemático (proporcional à área). Não são polígonos de CAR nem prova de propriedade, e áreas de categorias ou períodos distintos não representam estoque atual.
