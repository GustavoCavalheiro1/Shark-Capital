"""Shark Capital · Desafio Safra Top Gestor 2026 — app Streamlit (100% Python)."""
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

BASE = Path(__file__).parent
VERDE, COBRE, AREIA, ROSA, CINZA, VERDE2 = "#2A4A36", "#C87A3C", "#D9BC8A", "#A33B3B", "#7A8B80", "#5E8A6E"
AVISO = ("Projeto acadêmico e simulado. Não constitui oferta nem recomendação de compra ou venda de "
         "valores mobiliários. Resultados passados não garantem resultados futuros.")

st.set_page_config(page_title="Shark Capital · Safra Top Gestor 2026", page_icon="🦈", layout="wide")
st.markdown(
    f"""<style>
    h1,h2,h3 {{font-family: Georgia, 'Times New Roman', serif; color:{VERDE};}}
    div[data-testid="stMetricValue"] {{font-family: Georgia, serif; color:{VERDE};}}
    </style>""", unsafe_allow_html=True)


def estilo(fig, h=380, **kw):
    fig.update_layout(height=h, margin=dict(l=10, r=10, t=50, b=10), plot_bgcolor="white",
                      font=dict(family="Calibri, Arial", size=13), **kw)
    fig.update_xaxes(gridcolor="#E3E8E4")
    fig.update_yaxes(gridcolor="#E3E8E4")
    return fig


def barras(rotulos, valores, titulo, fmt, horizontal=True, h=380):
    cores = [ROSA if v < 0 else VERDE for v in valores]
    fig = go.Figure(go.Bar(x=valores if horizontal else rotulos, y=rotulos if horizontal else valores,
                           orientation="h" if horizontal else "v", marker_color=cores,
                           text=[fmt.format(v) for v in valores], textposition="outside", cliponaxis=False))
    fig.update_layout(title=titulo)
    if horizontal:
        fig.update_yaxes(autorange="reversed")
    return estilo(fig, h)


@st.cache_data
def carregar():
    return pd.read_csv(BASE / "data" / "areas.csv"), pd.read_csv(BASE / "data" / "brasil_borda.csv")


# ---------- Cabeçalho ----------
c1, c2 = st.columns([1, 3], vertical_alignment="center")
c1.image(str(BASE / "assets" / "logo.jpg"), width="stretch")
with c2:
    st.caption("DESAFIO TOP GESTOR · SAFRA 2026")
    st.title("Shark Capital")
    st.markdown("*Risco mapeado. Convicção com método.* Fundo Multimercado Macro (simulado).")
    st.caption(AVISO)

abas = st.tabs(["Resultado", "Tese e cenário", "Carteira e risco", "3ª entrega", "Feedback da banca",
                "BrasilAgro", "Fontes"])

# ---------- Resultado ----------
with abas[0]:
    st.header("Do 3º lugar no mês 1 ao 8º no acumulado")
    a, b, c = st.columns(3)
    a.metric("1º mês · nota geral", "8,6250", "3º no ranking do mês", delta_color="off")
    b.metric("2º mês · nota cumulativa", "8,0861", "5º no ranking geral", delta_color="off")
    c.metric("3º mês · nota acumulada", "7,5179", "8º no ranking geral", delta_color="off")
    notas = pd.DataFrame({"Mês": ["Mês 1", "Mês 2", "Mês 3"], "Nota": [8.6250, 8.0861, 7.5179]})
    fig = go.Figure(go.Scatter(x=notas["Mês"], y=notas["Nota"], mode="lines+markers+text",
                               text=notas["Nota"].map(lambda v: f"{v:.4f}".replace(".", ",")),
                               textposition="top center", line=dict(color=VERDE, width=3),
                               marker=dict(size=11, color=COBRE)))
    fig.update_layout(title="Evolução da nota", yaxis=dict(range=[6.5, 9.5]))
    rk = go.Figure(go.Scatter(x=["Mês 1", "Mês 2", "Mês 3"], y=[3, 5, 8], mode="lines+markers+text",
                              text=["3º", "5º", "8º"], textposition="bottom center",
                              line=dict(color=COBRE, width=3), marker=dict(size=14, color=VERDE)))
    rk.update_layout(title="Posição no ranking (1º no topo)", yaxis=dict(autorange="reversed", range=[10, 1], dtick=1))
    g1, g2 = st.columns(2)
    g1.plotly_chart(estilo(fig, 340), width="stretch")
    g2.plotly_chart(estilo(rk, 340), width="stretch")
    st.info("O grupo foi desclassificado após o 3º mês e não avançou à etapa final. "
            "Notas e posições seguem a devolutiva da organização, sem reinterpretação.")

# ---------- Tese e cenário ----------
with abas[1]:
    st.header("Mapear a reação. Não fingir previsão")
    st.markdown("> “Acertar a direção do mercado é frequentemente sorte. "
                "Mapear a reação do próprio portfólio é trabalho.”")
    p1, p2, p3 = st.columns(3)
    p1.subheader("01 · Expor a hipótese"); p1.write("O que precisa acontecer para a tese se confirmar?")
    p2.subheader("02 · Dimensionar o risco"); p2.write("Quanto da carteira responde a cada fator?")
    p3.subheader("03 · Registrar o erro"); p3.write("O que falhou e o que o dado ensinou?")
    st.divider()
    st.subheader("Cenário · carta de setembro de 2026")
    m = st.columns(4)
    m[0].metric("Selic", "13,75%", help="Após cinco cortes seguidos de 0,25 p.p.; Copom de 16/09/2026.")
    m[1].metric("Focus · PIB 2026", "1,89%", help="Projeção citada na carta de 14/09/2026.")
    m[2].metric("Focus · inflação 2026", "4,90%", help="Abaixo de 5% pela primeira vez desde maio.")
    m[3].metric("Câmbio · Focus", "R$ 5,20", help="Patamar estável havia 13 semanas na carta.")
    st.write("A desaceleração e o prêmio de risco fiscal estão ligados: atividade mais fraca pode reduzir a "
             "arrecadação, enquanto o gasto público sustenta o crescimento. É essa cadeia, e não uma promessa "
             "de direção, que organiza a carteira.")
    st.caption("Valores reproduzem a carta e são um recorte histórico, não cotações ou projeções atuais.")
    st.subheader("Três cenários")
    cen = pd.DataFrame({
        "Cenário": ["Prêmio fiscal cede", "Prêmio fiscal sobe", "Juro americano alto por mais tempo"],
        "Probabilidade": ["35% (antes 45%)", "45% (antes 40%)", "20% (antes 15%)"],
        "Leitura": ["Fluxo continua entrando; ganham bolsa, NTN-B e juros curtos; perdem dólar e posição tomada.",
                    "Dívida volta ao centro do debate e a curva abre na ponta longa; a carteira carrega mais proteção.",
                    "Bolsa BR, BDRs e S&P perdem juntos; dólar protege, mas o Treasury pode perder valor."]})
    d_c, t_c = st.columns([1, 1.4])
    ro = go.Figure(go.Pie(labels=cen["Cenário"], values=[35, 45, 20], hole=.55, sort=False,
                          marker=dict(colors=[VERDE2, COBRE, VERDE], line=dict(color="white", width=2)),
                          textinfo="label+percent", textfont_size=13, showlegend=False))
    ro.update_layout(title="Probabilidades da carta", height=340, margin=dict(l=10, r=10, t=50, b=10))
    d_c.plotly_chart(ro, width="stretch")
    ant = go.Figure()
    ant.add_bar(x=["Cede", "Sobe", "Juro EUA"], y=[45, 40, 15], name="Antes", marker_color=AREIA)
    ant.add_bar(x=["Cede", "Sobe", "Juro EUA"], y=[35, 45, 20], name="Carta de set/2026", marker_color=VERDE)
    ant.update_layout(title="Mudança de probabilidade (%)", barmode="group")
    t_c.plotly_chart(estilo(ant, 340), width="stretch")
    st.dataframe(cen, hide_index=True, width="stretch")
    st.caption("Probabilidades são premissas da carta de setembro de 2026, não estimativas atualizadas.")

# ---------- Carteira e risco ----------
with abas[2]:
    st.header("Três blocos, 115% de exposição bruta")
    col1, col2 = st.columns([1, 1])
    with col1:
        st.plotly_chart(barras(["Renda fixa Brasil", "Renda variável Brasil", "Internacional"], [55, 20, 40],
                               "Exposição por bloco (% do PL)", "{:.0f}%", h=300), width="stretch")
    with col2:
        st.markdown("""
- **Renda fixa Brasil (55%):** NTN-B 2031 (20% do PL), DI1F27 aplicado e DI1F31 tomado.
- **Renda variável Brasil (20%):** EQTL3, TAEE11, PETR4, VBBR3, SUZB3, ITUB4 e WEGE3; seis com 3% e Vibra com 2%.
- **Internacional (40%):** dólar 15%, Treasury 10Y 7%, S&P 500 futuro 7% e BDRs 11%.
""")
        st.caption("A soma supera 100% por causa das exposições via derivativos.")
    ids = [("Renda fixa Brasil", "NTN-B 2031", 20), ("Renda fixa Brasil", "DI1F27 (aplicado)", 20),
           ("Renda fixa Brasil", "DI1F31 (tomado)", 15),
           ("Renda variável Brasil", "EQTL3", 3), ("Renda variável Brasil", "TAEE11", 3),
           ("Renda variável Brasil", "PETR4", 3), ("Renda variável Brasil", "VBBR3", 2),
           ("Renda variável Brasil", "SUZB3", 3), ("Renda variável Brasil", "ITUB4", 3),
           ("Renda variável Brasil", "WEGE3", 3),
           ("Internacional", "Dólar", 15), ("Internacional", "Treasury 10Y", 7), ("Internacional", "S&P 500 fut.", 7),
           ("Internacional", "JPMC34", 4), ("Internacional", "MSFT34", 3), ("Internacional", "BERK34", 2),
           ("Internacional", "VISA34", 2)]
    blocos = {"Renda fixa Brasil": 55, "Renda variável Brasil": 20, "Internacional": 40}
    sb = go.Figure(go.Sunburst(
        labels=list(blocos) + [i[1] for i in ids], parents=[""] * 3 + [i[0] for i in ids],
        values=[None] * 3 + [i[2] for i in ids], branchvalues="remainder", insidetextorientation="radial",
        marker=dict(colors=[VERDE, COBRE, VERDE2] + [VERDE] * 3 + [COBRE] * 7 + [VERDE2] * 7)))
    sb.update_layout(title="Mapa da carteira (% do PL; dados da 3ª entrega)", height=520,
                     margin=dict(l=10, r=10, t=50, b=10))
    gv = go.Figure(go.Indicator(mode="gauge+number", value=0.81, number=dict(suffix="%", valueformat=".2f"),
                                title=dict(text="VaR diário 99% × limite de 3,00%"),
                                gauge=dict(axis=dict(range=[0, 3]), bar=dict(color=VERDE),
                                           steps=[dict(range=[0, 1.5], color="#E3EDE5"),
                                                  dict(range=[1.5, 2.4], color=AREIA),
                                                  dict(range=[2.4, 3], color="#E8B4B4")],
                                           threshold=dict(line=dict(color=ROSA, width=4), value=3))))
    gv.update_layout(height=300, margin=dict(l=30, r=30, t=60, b=10))
    sb_c, gv_c = st.columns([1.4, 1])
    sb_c.plotly_chart(sb, width="stretch")
    gv_c.plotly_chart(gv, width="stretch")
    st.caption("Soma da carteira: 115% (renda fixa 55% + ações 20% + internacional 40%). DI1F31 tomado entra como "
               "exposição absoluta; o sinal está no texto.")
    st.subheader("Decisões da 2ª entrega")
    d1, d2 = st.columns(2)
    d1.metric("Treasury 10Y", "7%", "-3 p.p. (de 10%)", delta_color="off")
    d2.metric("BDR", "NVDC34 → BERK34")
    st.write("A nota do grupo diz que a troca busca melhorar a relação risco/contribuição, sem afirmar que a "
             "NVIDIA esteja sobrevalorizada. Riscos remanescentes de Berkshire: sucessão e execução, grandes "
             "aquisições com possível redução de caixa e exposição indireta à tecnologia (em especial Apple).")
    st.subheader("Risco quantitativo")
    r = st.columns(3)
    r[0].metric("VaR diário · 99%", "0,81%", "limite 3,00% (uso de 27%)", delta_color="off")
    r[1].metric("Teste de estresse", "3,24%", "gatilho citado: 5% ao mês", delta_color="off")
    r[2].metric("Posição em juros", "-0,31 pt", "maior perda individual", delta_color="inverse")
    st.write("Equatorial e Taesa somaram +0,82 ponto no período. A carta registra que as ações compensaram "
             "parte do efeito da posição direcional em juros.")

# ---------- 3ª entrega ----------
with abas[3]:
    st.header("7,21% nominal: 503,8% do CDI, alfa de 403,8%")
    k = st.columns(3)
    k[0].metric("Retorno acumulado**", "7,21%")
    k[1].metric("% do CDI**", "503,8%")
    k[2].metric("Alfa**", "403,8% do CDI")
    ativos = {"NTN-B 2031": .28, "DI1 JAN/27": 0, "DI1 JAN/31": -.20, "FUT DOL": .58, "FUT TSY 10Y": -.06,
              "EQTL3": -.04, "TAEE11": .12, "PETR4": -.48, "SUZB3": .47, "ITUB4": .04, "WEGE3": .46,
              "FUT ISP": -.12, "MSFT34": .11, "JPMC34": .29, "BERK34": .27, "VISA34": .27, "CAIXA": .73}
    st.plotly_chart(barras(list(ativos), list(ativos.values()), "Retorno nominal por ativo (17/08 a 04/09/2026)",
                           "{:.2f}%", horizontal=False, h=420), width="stretch")
    wf = go.Figure(go.Waterfall(x=list(ativos) + ["Soma"], y=list(ativos.values()) + [0],
                                measure=["relative"] * len(ativos) + ["total"],
                                increasing=dict(marker_color=VERDE), decreasing=dict(marker_color=ROSA),
                                totals=dict(marker_color=COBRE), connector=dict(line=dict(color=CINZA)),
                                text=[f"{v:+.2f}%" for v in ativos.values()] + [f"{sum(ativos.values()):.2f}%"],
                                textposition="outside"))
    wf.update_layout(title="Cascata: contribuição acumulada dos ativos listados (soma aritmética, % nominal)")
    wf.update_xaxes(tickangle=-45)
    st.plotly_chart(estilo(wf, 460), width="stretch")
    grupos = {"S&P + BDR": 57.2, "IPCA + PRÉ": 56.6, "MOEDAS": 40.5, "IBOV + IBX100": 39.3, "TREASURY": -4.2}
    st.plotly_chart(barras(list(grupos), list(grupos.values()), "Alfa por grupo (% do CDI, 17/08 a 04/09/2026)",
                           "{:.1f}%", h=330), width="stretch")
    st.caption("* 17/08–04/09/2026. ** 17/08–04/09 e 21/09–09/10/2026: duas janelas, não um período contínuo. "
               "Não inferimos causalidade.")

# ---------- Feedback ----------
with abas[4]:
    st.header("O que a banca reconheceu e o que pediu")
    st.subheader("Análise setorial 2026 · média 3,333 de 5")
    crit = {"Avaliação de mercado": 4, "Análise de setor": 4, "Profundidade": 4, "Premissas e consistência": 3,
            "Médio prazo do setor": 3, "Apresentação": 3, "Recomendação final": 3, "Integração ESG": 3,
            "Integração de IA": 3}
    st.plotly_chart(barras(list(crit), list(crit.values()), "Nota por critério (escala 1–5)", "{:.0f}", h=380),
                    width="stretch")
    rd = go.Figure(go.Scatterpolar(r=list(crit.values()) + [list(crit.values())[0]],
                                   theta=list(crit) + [list(crit)[0]], fill="toself",
                                   line=dict(color=VERDE), fillcolor="rgba(42,74,54,.25)", name="Shark Capital"))
    rd.update_layout(title="Radar dos critérios (1 a 5)", polar=dict(radialaxis=dict(range=[0, 5], dtick=1)),
                     height=420, margin=dict(l=60, r=60, t=60, b=30), showlegend=False)
    st.plotly_chart(rd, width="stretch")
    st.markdown("""
- Custo elevado da dívida e pressão do cenário macro sobre os produtores, central para a BrasilAgro como operadora de fazendas.
- Mais revisão e ensaio para uma apresentação fluida e organizada.
- O desconto do NAV se liga ao preço de contrato da soja (ou da commodity principal): é como o produtor atrela o preço da fazenda ao fluxo de caixa. Commodities descontadas pressionaram AGRO3.
""")
    st.subheader("Carta da 3ª entrega")
    e1, e2, e3 = st.columns(3)
    e1.markdown("**Especialista · pontos fortes**\n\nMensuração do consenso (queda de 167 pb do DI 2031 e devolução de 33 pb até 23/10), comparação com o Focus e leitura de que num choque fiscal o impacto pode vir pelo múltiplo das empresas.")
    e2.markdown("**Especialista · desenvolvimento**\n\nConcentração de fator: renda fixa e ações brasileiras somavam 75% do PL. Sugeriu estresse combinado (DI longo +100 pb e Ibovespa −15%) e gatilhos explícitos de redução ou saída.")
    e3.markdown("**Generalista**\n\nCarta mais madura e bem amarrada, com tese central clara e transparência sobre erros e decisões de manter ou ampliar posições.")
    st.caption("Resumo dos comentários da organização; não constitui recomendação de investimento.")

# ---------- BrasilAgro ----------
with abas[5]:
    areas, borda = carregar()
    st.header("BrasilAgro (AGRO3): resultado, caixa e terra")
    st.markdown("**Posição no relatório: Neutro / acompanhar.** *A pergunta central não é quanto valem as terras, "
                "e sim quanto desse valor vira caixa, em que prazo e com que risco.*")
    q = st.columns(4)
    q[0].metric("Resultado líquido · FY26", "-R$ 90,0 mi", "FY23: R$ 268,5 mi", delta_color="off")
    q[1].metric("EBIT · FY26", "-R$ 52,9 mi", "FY23: R$ 275,8 mi", delta_color="off")
    q[2].metric("Dívida bruta · FY26", "R$ 1.024,3 mi", "FY23: R$ 554,6 mi", delta_color="off")
    q[3].metric("Ganho c/ venda de fazendas", "R$ 2,1 mi", "FY23: R$ 346,1 mi", delta_color="off")
    fy = ["FY23", "FY24", "FY25", "FY26"]
    serie = pd.DataFrame({
        "Indicador (R$ mi)": ["Receita líquida", "EBIT", "Lucro bruto", "Caixa e aplicações", "Dívida bruta",
                              "Ganho com venda de fazendas", "Resultado líquido"],
        "FY23": [903.4, 275.8, 393.7, 412.0, 554.6, 346.1, 268.5],
        "FY24": [771.1, 185.8, 311.9, 209.6, 681.9, 248.4, 226.9],
        "FY25": [877.4, 205.0, 338.2, 159.8, 885.5, 180.1, 138.0],
        "FY26": [891.7, -52.9, 96.3, 203.2, 1024.3, 2.1, -90.0]}).set_index("Indicador (R$ mi)")
    fig = go.Figure()
    fig.add_bar(x=fy, y=serie.loc["Ganho com venda de fazendas"], name="Ganho com venda de fazendas", marker_color=AREIA)
    fig.add_bar(x=fy, y=serie.loc["Resultado líquido"], name="Resultado líquido", marker_color=VERDE)
    fig.update_layout(title="A venda de terra deixou de sustentar o resultado (R$ mi)", barmode="group")
    st.plotly_chart(estilo(fig, 360), width="stretch")
    liq = serie.loc["Dívida bruta"] - serie.loc["Caixa e aplicações"]
    dv = go.Figure()
    dv.add_bar(x=fy, y=serie.loc["Dívida bruta"], name="Dívida bruta", marker_color=VERDE)
    dv.add_bar(x=fy, y=serie.loc["Caixa e aplicações"], name="Caixa e aplicações", marker_color=AREIA)
    dv.add_trace(go.Scatter(x=fy, y=liq, name="Dívida bruta − caixa", mode="lines+markers+text",
                            text=[f"{v:,.0f}" for v in liq], textposition="top center",
                            line=dict(color=COBRE, width=3)))
    dv.add_trace(go.Scatter(x=fy, y=serie.loc["EBIT"], name="EBIT", mode="lines+markers",
                            line=dict(color=ROSA, width=2, dash="dot")))
    dv.update_layout(title="Alavancagem: dívida, caixa e EBIT (R$ mi)", barmode="group",
                     legend=dict(orientation="h", y=-0.15))
    st.plotly_chart(estilo(dv, 400), width="stretch")
    st.dataframe(serie.style.format("{:,.1f}"), width="stretch")
    st.caption("FY23 da DFP de 30/06/2023; FY24–FY26 do modelo DFP/SOTP do relatório. Dívida líquida simples/EBITDA "
               "ajustado de 8,3× em FY26 (estimativa do relatório). Data-base 02/11/2026; material de uso interno.")

    st.subheader("Mapa esquemático: 24 registros de áreas")
    cats = {"Própria": VERDE, "Parceria": VERDE2, "Parceria histórica": AREIA, "Vendida": COBRE}
    marcar = st.multiselect("Categorias", list(cats), default=list(cats))
    fig = go.Figure(go.Scatter(x=borda["lon"], y=borda["lat"], mode="lines", line=dict(color=CINZA, width=1),
                               fill="toself", fillcolor="rgba(237,241,236,.8)", hoverinfo="skip", showlegend=False))
    for cat in marcar:
        d = areas[areas["category"] == cat]
        fig.add_trace(go.Scatter(
            x=d["lon"], y=d["lat"], mode="markers", name=cat,
            marker=dict(color=cats[cat], size=(d["hectares"] ** 0.5 / 5).clip(8, 40), opacity=.8,
                        line=dict(color="white", width=1)),
            customdata=d[["name", "municipality", "hectares", "radiusKm", "period"]].values,
            hovertemplate="<b>%{customdata[0]}</b><br>%{customdata[1]}<br>%{customdata[2]:,.0f} ha · raio eq. "
                          "%{customdata[3]:.1f} km<br>%{customdata[4]}<extra></extra>"))
    fig.update_xaxes(visible=False)
    fig.update_yaxes(visible=False, scaleanchor="x", scaleratio=1)
    st.plotly_chart(estilo(fig, 560, legend=dict(orientation="h", y=-0.02)), width="stretch")
    resumo = areas.groupby("category").agg(registros=("id", "count"), hectares=("hectares", "sum"))
    c_a, c_b = st.columns([1, 2])
    c_a.dataframe(resumo.style.format({"hectares": "{:,.0f}"}), width="stretch")
    c_b.warning("Coordenadas são referências municipais aproximadas e o tamanho dos pontos é esquemático "
                "(proporcional à área): não são polígonos de CAR nem prova de propriedade. Categorias e períodos "
                "distintos não somam estoque atual. CAR/SIGEF dos 24 imóveis não confirmado e sem validação "
                "independente de desmatamento após 2018 — limitação de verificação, não prova de irregularidade.")
    with st.expander("Tabela completa e fontes"):
        st.dataframe(areas[["name", "category", "municipality", "hectares", "radiusKm", "period", "areaNote",
                            "sourceUrl"]], hide_index=True, width="stretch")

# ---------- Fontes ----------
with abas[6]:
    st.header("Fontes e transparência")
    st.markdown("""
- Carta de gestão da 2ª entrega (setembro/2026) e imagens de resultado dos meses 1 e 2
- PDF de atribuição de performance da 3ª entrega
- Feedback do especialista na análise setorial 2026 (Banco Safra)
- Nota de troca NVDC34 → BERK34 e relatório Shark Capital sobre BrasilAgro (FY23–FY26, uso interno)
- CSV de áreas e raios esquemáticos; Chain Reaction Research (2018); IBGE (contorno do Brasil)
""")
    st.caption(AVISO + " Dados refletem os períodos das fontes e não devem ser tratados como atuais sem verificação.")
