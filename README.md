# Conferência de pulverização

Ferramenta de campo para conferir os parâmetros de uma aplicação com drone **DJI Agras T70P**.

Abre no navegador do celular, em abas:

- **Calibração** — vazão necessária a partir de taxa, faixa e velocidade, conferida contra os limites do T70P.
- **Condições e gota** — Delta T, vento, temperatura, umidade, altura, tamanho de gota e inversão térmica. Puxa o clima da sua localização pela Open-Meteo.
- **Calda e tanque** — calda total, número de tanques e produto por tanque.
- **Relatório pós-voo** — taxa real contra a planejada, diário no próprio aparelho e registro pronto para copiar.
- **Limites do T70P** — especificações oficiais da DJI.

## De onde vêm as regras

- Delta T, vento e sinais de inversão: GRDC, *Practical tips for spraying* (jan/2025) e *Surface temperature inversions*.
- Classes de gota: ASABE S572.3 / ISO 25358, valores aproximados de DV0.5.
- Altura e deposição: Cunha e colaboradores, *Revista Ciência Agronômica*, 2023.
- Limites do drone: página de especificações e manual do T70P, em ag.dji.com.
- Clima: [Open-Meteo](https://open-meteo.com), sem chave de API.

As cores de temperatura, umidade e Delta T seguem a tabela que cruza temperatura com umidade: verde de 2 a 8, amarelo abaixo de 2 e de 8 a 10, vermelho acima de 10 (Grupo Coxilha, UFSM).

Os limites de uso da bomba e a tolerância do pós-voo são regra interna deste app, sem norma que as sustente.

A Portaria MAPA nº 298/2021 não fixa limite de vento, temperatura ou umidade: obriga a avaliar as condições, registrar os dados de cada aplicação, manter 20 m de povoação, moradia isolada, manancial, APP e reserva legal, e guardar os registros por dois anos. Quem fixa limite é a bula.

Ferramenta de apoio ao operador. Não substitui a bula nem o receituário agronômico.
