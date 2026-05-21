--
-- PostgreSQL database dump
--

SET search_path = public, pg_catalog;

--
-- TOC entry 1574 (class 1259 OID 16393)
-- Dependencies: 5
-- Name: acesso; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE acesso (
    id_user integer NOT NULL,
    usuario character varying(20),
    pwd character varying(8),
    nivel smallint
);


ALTER TABLE public.acesso OWNER TO postgres;

--
-- TOC entry 1576 (class 1259 OID 16399)
-- Dependencies: 5
-- Name: bases; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE bases (
    id_base integer NOT NULL,
    codigo character varying(10),
    descr character varying(50),
    tag character varying(1),
    id_linha integer,
    limite double precision,
    obs character varying(255)
);


ALTER TABLE public.bases OWNER TO postgres;

--
-- TOC entry 1575 (class 1259 OID 16396)
-- Dependencies: 5
-- Name: calculadora; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE calculadora (
    id_calculadora integer NOT NULL,
    descr character varying(50),
    coeficiente double precision,
    tag character varying(1),
    id_prodimg integer,
    id_linha integer
);


ALTER TABLE public.calculadora OWNER TO postgres;

--
-- TOC entry 1577 (class 1259 OID 16402)
-- Dependencies: 5
-- Name: canisters; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE canisters (
    id_canister integer NOT NULL,
    canister integer,
    id_maquina integer,
    nivelmax double precision,
    nivel1 double precision,
    nivel2 double precision,
    nivel3 double precision
);


ALTER TABLE public.canisters OWNER TO postgres;

--
-- TOC entry 1587 (class 1259 OID 16434)
-- Dependencies: 5
-- Name: clientes; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE clientes (
    id_cliente integer NOT NULL,
    nome character varying(50),
    endereco character varying(50),
    bairro character varying(30),
    complemento character varying(40),
    cidade character varying(40),
    uf character varying(2),
    cep character varying(9),
    fone character varying(13),
    fax character varying(13),
    celular character varying(13),
    email character varying(50),
    tp_pessoa character varying(1),
    rg_insc character varying(30),
    cpf_cnpj character varying(18),
    dt_nasc date,
    dt_cad date,
    sexo character varying(1),
    contato character varying(50),
    dt_atual date,
    obs character varying(255),
    tag character varying(1)
);


ALTER TABLE public.clientes OWNER TO postgres;

--
-- TOC entry 1602 (class 1259 OID 16479)
-- Dependencies: 5
-- Name: compras; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE compras (
    id_compra integer NOT NULL,
    data date,
    vlr_total double precision
);


ALTER TABLE public.compras OWNER TO postgres;

--
-- TOC entry 1601 (class 1259 OID 16476)
-- Dependencies: 5
-- Name: conector; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE conector (
    keyuser character varying(20) NOT NULL,
    address integer
);


ALTER TABLE public.conector OWNER TO postgres;

--
-- TOC entry 1578 (class 1259 OID 16405)
-- Dependencies: 5
-- Name: configuracao; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE configuracao (
    id_conf integer NOT NULL,
    id_pais integer,
    tempo__limpa_bico double precision,
    funcaoobterpreco smallint,
    nomedaloja character varying(100),
    obs1 character varying(100),
    obs2 character varying(100),
    impcodbar smallint,
    imppreco smallint,
    impvolume smallint,
    mostra_preco boolean,
    mostra_formula boolean,
    arredonda_valor boolean,
    identifc_termica smallint,
    corantesmaximo double precision,
    data_atualizacao_preco date,
    controla_estoque boolean,
    versaobd character varying(10),
    databd date,
    direxporta character varying(100),
    dirimporta character varying(100),
    idioma character varying(20),
    instalacao character varying(10),
    backup character varying(100),
    keyaddress1 character varying(30),
    keyaddress2 character varying(30),
    keyaddress3 character varying(30),
    dirtextodosagem character varying(100),
    controla_operador boolean,
    dirtextopedido character varying(100),
    defaultcharset character varying(100),
    formulanopedido boolean,
    decimaisbalanca integer,
    intervalo_atualizacao character varying(72)
);


ALTER TABLE public.configuracao OWNER TO postgres;

--
-- TOC entry 1615 (class 1259 OID 36646)
-- Dependencies: 5
-- Name: corante_sobra; Type: TABLE; Schema: public; Owner: coral; Tablespace: 
--

CREATE TABLE corante_sobra (
    id_corante integer NOT NULL,
    sobra_ml double precision NOT NULL,
    serial_hd character varying(100)
);


ALTER TABLE public.corante_sobra OWNER TO coral;

--
-- TOC entry 1588 (class 1259 OID 16437)
-- Dependencies: 5
-- Name: corantes; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE corantes (
    id_corante integer NOT NULL,
    codigo character varying(10),
    canister integer,
    descr character varying(30),
    volumeemb_ml double precision,
    capacidade_ml double precision,
    volumeatual_ml double precision,
    volumemin_ml double precision,
    qtdeestoque_latas double precision,
    qtdeminestoque_latas double precision,
    tag character varying(1),
    r integer,
    g integer,
    b integer,
    fretecompra double precision,
    descontocompra double precision,
    encargofinanceirocompra double precision,
    lucrovenda double precision,
    impostos double precision,
    bonificacaocompra double precision,
    consumoperiodo double precision,
    sugestaocompra double precision,
    custoemb double precision,
    peso_especifico double precision,
    codigobarra character varying(20),
    sobra_corante double precision
);


ALTER TABLE public.corantes OWNER TO postgres;

--
-- TOC entry 1605 (class 1259 OID 16488)
-- Dependencies: 5
-- Name: corcolecao; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE corcolecao (
    id_colecao integer,
    cor_id character varying(30),
    pagina character varying(20)
);


ALTER TABLE public.corcolecao OWNER TO postgres;

--
-- TOC entry 1579 (class 1259 OID 16408)
-- Dependencies: 1893 1894 5
-- Name: corespadrao; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE corespadrao (
    id_cor integer NOT NULL,
    cor_id character varying(30),
    cor2_id character varying(50),
    cor1 character varying(15),
    sensacao integer,
    nome_cor character varying(50),
    tag character varying(1),
    obs character varying(255) DEFAULT ''::character varying,
    familia character varying(40) DEFAULT ''::character varying,
    tp_maquina character varying(1)
);


ALTER TABLE public.corespadrao OWNER TO postgres;

--
-- TOC entry 1589 (class 1259 OID 16440)
-- Dependencies: 5
-- Name: coresperson; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE coresperson (
    id_cor integer NOT NULL,
    cor_id character varying(30),
    cor2_id character varying(50),
    cor character varying(15),
    sensacao integer,
    nome_cor character varying(50)
);


ALTER TABLE public.coresperson OWNER TO postgres;

--
-- TOC entry 1580 (class 1259 OID 16413)
-- Dependencies: 5
-- Name: descricaoestoque; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE descricaoestoque (
    id_descrestoque integer NOT NULL,
    descr character varying(50),
    prod_consumido character varying(30),
    tipo character varying(20),
    status character varying(30),
    unit character varying(10)
);


ALTER TABLE public.descricaoestoque OWNER TO postgres;

--
-- TOC entry 1581 (class 1259 OID 16416)
-- Dependencies: 5
-- Name: embalagens; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE embalagens (
    id_emb integer NOT NULL,
    descr character varying(20),
    altura double precision,
    altura2 double precision,
    peso double precision,
    nominal double precision,
    tag character varying(1)
);


ALTER TABLE public.embalagens OWNER TO postgres;

--
-- TOC entry 1590 (class 1259 OID 16443)
-- Dependencies: 5
-- Name: estoque; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE estoque (
    id_estoque integer NOT NULL,
    data date,
    hora time without time zone,
    motivo character varying(255),
    tipo integer,
    id_produto integer,
    id_corante integer,
    id_paraestat integer,
    descrproduto character varying(200),
    qtde double precision
);


ALTER TABLE public.estoque OWNER TO postgres;

--
-- TOC entry 1591 (class 1259 OID 16446)
-- Dependencies: 5
-- Name: formacaopreco; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE formacaopreco (
    id_formpreco integer NOT NULL,
    ipicompra integer,
    fretecompra double precision,
    descontocompra double precision,
    encargofinanceirocompra double precision,
    icmscompra double precision,
    flagsubsttributaria character varying(1),
    lucrosubsttributaria integer,
    icmsvenda double precision,
    pisfaturamento double precision,
    cofinsfaturamento double precision,
    contrsocialfaturamento double precision,
    irpresumidofaturamento double precision,
    lucrovenda double precision,
    bonificacaocompra double precision,
    imposto double precision
);


ALTER TABLE public.formacaopreco OWNER TO postgres;

--
-- TOC entry 1582 (class 1259 OID 16419)
-- Dependencies: 5
-- Name: frmpadrao; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE frmpadrao (
    id_formula integer NOT NULL,
    cor_id character varying(30),
    formula character varying(130),
    data_cad date,
    data_alt date,
    obs character varying(255),
    tag character varying(1),
    baixa_cobertura integer,
    id_base integer,
    id_emb integer,
    id_linha integer,
    grupopreco character varying(1)
);


ALTER TABLE public.frmpadrao OWNER TO postgres;

--
-- TOC entry 1606 (class 1259 OID 16491)
-- Dependencies: 5
-- Name: frmperson; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE frmperson (
    id_formula integer NOT NULL,
    cor_id character varying(25),
    cor2_id character varying(25),
    colecao character varying(50),
    descr character varying(20),
    formula character varying(130),
    data_cad date,
    data_alt date,
    obs character varying(255),
    tag character varying(1),
    id_base integer,
    id_emb integer,
    id_linha integer,
    baixa_cobertura integer,
    grupopreco character varying(1),
    id_sensacao integer
);


ALTER TABLE public.frmperson OWNER TO postgres;

--
-- TOC entry 1611 (class 1259 OID 16502)
-- Dependencies: 5
-- Name: idcliente; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE idcliente
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.idcliente OWNER TO postgres;

--
-- TOC entry 1610 (class 1259 OID 16500)
-- Dependencies: 5
-- Name: idcoresperson; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE idcoresperson
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.idcoresperson OWNER TO postgres;

--
-- TOC entry 1612 (class 1259 OID 16504)
-- Dependencies: 5
-- Name: idestoque; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE idestoque
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.idestoque OWNER TO postgres;

--
-- TOC entry 1613 (class 1259 OID 16506)
-- Dependencies: 5
-- Name: idfrmperson; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE idfrmperson
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.idfrmperson OWNER TO postgres;

--
-- TOC entry 1609 (class 1259 OID 16498)
-- Dependencies: 5
-- Name: iditemvenda; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE iditemvenda
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.iditemvenda OWNER TO postgres;

--
-- TOC entry 1608 (class 1259 OID 16496)
-- Dependencies: 5
-- Name: idprodfinal; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE idprodfinal
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.idprodfinal OWNER TO postgres;

--
-- TOC entry 1607 (class 1259 OID 16494)
-- Dependencies: 5
-- Name: idvenda; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE idvenda
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE public.idvenda OWNER TO postgres;

--
-- TOC entry 1603 (class 1259 OID 16482)
-- Dependencies: 5
-- Name: itenscompra; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE itenscompra (
    id_item_com integer NOT NULL,
    descricao character varying(50),
    quant double precision,
    valor double precision,
    id_prodbase integer,
    id_corante integer,
    id_compra integer
);


ALTER TABLE public.itenscompra OWNER TO postgres;

--
-- TOC entry 1600 (class 1259 OID 16473)
-- Dependencies: 5
-- Name: itensvendas; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE itensvendas (
    id_item_venda integer NOT NULL,
    valor double precision,
    valororiginal double precision,
    valorbase double precision,
    valorcorantes double precision,
    custooriginal double precision,
    custobase double precision,
    custocorantes double precision,
    hora time without time zone,
    status character varying(10),
    id_venda integer,
    id_prodfinal integer,
    local_aplic character varying(60),
    obs character varying(255),
    operador character varying(20)
);


ALTER TABLE public.itensvendas OWNER TO postgres;

--
-- TOC entry 1592 (class 1259 OID 16449)
-- Dependencies: 5
-- Name: limitesbases; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE limitesbases (
    id_limitebase integer NOT NULL,
    limiteinferior double precision,
    limitesuperior double precision
);


ALTER TABLE public.limitesbases OWNER TO postgres;

--
-- TOC entry 1593 (class 1259 OID 16452)
-- Dependencies: 5
-- Name: linha; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE linha (
    id_linha integer NOT NULL,
    descr character varying(50),
    tag character varying(1),
    id_prodimagem integer,
    tp_maquina character varying(1)
);


ALTER TABLE public.linha OWNER TO postgres;

--
-- TOC entry 1594 (class 1259 OID 16455)
-- Dependencies: 5
-- Name: loja; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE loja (
    nome_loja character varying(50),
    endereco character varying(50),
    bairro character varying(30),
    cidade character varying(50),
    uf character varying(2),
    cep character varying(9),
    fone character varying(13),
    fax character varying(13),
    email character varying(50),
    cnpj character varying(14),
    letramaquina character varying(1)
);


ALTER TABLE public.loja OWNER TO postgres;

--
-- TOC entry 1583 (class 1259 OID 16422)
-- Dependencies: 5
-- Name: maquinas; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE maquinas (
    id_maquina integer NOT NULL,
    maquina character varying(30),
    tipo character varying(10),
    unidade double precision,
    fracao double precision,
    impulso double precision,
    nr_serie character varying(20)
);


ALTER TABLE public.maquinas OWNER TO postgres;

--
-- TOC entry 1584 (class 1259 OID 16425)
-- Dependencies: 5
-- Name: paises; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE paises (
    id_pais integer NOT NULL,
    pais character varying(30),
    nomeicinolocal character varying(40),
    unit double precision,
    fraction double precision,
    diiimpostos character varying(50),
    site character varying(50)
);


ALTER TABLE public.paises OWNER TO postgres;

--
-- TOC entry 1614 (class 1259 OID 36638)
-- Dependencies: 5
-- Name: pin; Type: TABLE; Schema: public; Owner: coral; Tablespace: 
--

CREATE TABLE pin (
    codigo character varying(15) NOT NULL,
    dt_ultilizacao timestamp without time zone NOT NULL,
    id_corante integer NOT NULL,
    cnpj character varying(14) NOT NULL,
    dt_envio date,
    modo_envio character varying(100),
    id_dosadora integer NOT NULL,
    versao_bd character varying(10) NOT NULL,
    versao_exe character varying(10) NOT NULL,
    nomepc character varying(100) NOT NULL,
    serialhd character varying(100),
    sobra_ml double precision
);


ALTER TABLE public.pin OWNER TO coral;

--
-- TOC entry 1585 (class 1259 OID 16428)
-- Dependencies: 5
-- Name: produtobase; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE produtobase (
    id_prodbase integer NOT NULL,
    validade double precision,
    tag character varying(1),
    qtde double precision,
    qtde_min double precision,
    id_linha integer,
    id_emb integer,
    id_base integer,
    fretecompra double precision,
    descontocompra double precision,
    bonificacaocompra double precision,
    encargofinanceirocompra double precision,
    lucrovenda double precision,
    impostos double precision,
    descontovendamaximo double precision,
    codigoetiqueta character varying(6),
    consumoperiodo double precision,
    sugestaocompra double precision,
    grupopreco character varying(1),
    custo double precision,
    preco_min double precision,
    codigobarra character varying(20)
);


ALTER TABLE public.produtobase OWNER TO postgres;

--
-- TOC entry 1595 (class 1259 OID 16458)
-- Dependencies: 5
-- Name: produtofinal; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE produtofinal (
    id_prodfinal integer NOT NULL,
    cor_id character varying(40),
    cor2_id character varying(60),
    formula character varying(150),
    tab_form integer,
    emb_padrao integer,
    id_formula integer,
    id_prodbase integer,
    volumetotal double precision,
    baixa_cobertura integer,
    nome_cor character varying(50)
);


ALTER TABLE public.produtofinal OWNER TO postgres;

--
-- TOC entry 1596 (class 1259 OID 16461)
-- Dependencies: 5
-- Name: reaproveitaveis; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE reaproveitaveis (
    id_reap integer NOT NULL,
    id_base integer,
    id_linha integer,
    id_emb integer,
    formula character varying(130),
    id_itemvenda integer,
    data date,
    volume_final double precision
);


ALTER TABLE public.reaproveitaveis OWNER TO postgres;

--
-- TOC entry 1597 (class 1259 OID 16464)
-- Dependencies: 5
-- Name: sensacao; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE sensacao (
    id_sensacao integer NOT NULL,
    descricao character varying(15)
);


ALTER TABLE public.sensacao OWNER TO postgres;

--
-- TOC entry 1598 (class 1259 OID 16467)
-- Dependencies: 5
-- Name: status; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE status (
    id_status integer NOT NULL,
    status character varying(20)
);


ALTER TABLE public.status OWNER TO postgres;

--
-- TOC entry 1586 (class 1259 OID 16431)
-- Dependencies: 5
-- Name: tabformulas; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE tabformulas (
    id_tabformulas integer NOT NULL,
    descricao character varying(50),
    tabformulas character varying(30),
    tabcor character varying(30)
);


ALTER TABLE public.tabformulas OWNER TO postgres;

--
-- TOC entry 1604 (class 1259 OID 16485)
-- Dependencies: 5
-- Name: vendas; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE vendas (
    id_venda integer NOT NULL,
    data date,
    vlr_total double precision,
    status character varying(10),
    id_cliente integer,
    id_vendedor integer
);


ALTER TABLE public.vendas OWNER TO postgres;

--
-- TOC entry 1599 (class 1259 OID 16470)
-- Dependencies: 5
-- Name: vendedores; Type: TABLE; Schema: public; Owner: postgres; Tablespace: 
--

CREATE TABLE vendedores (
    id_vendedor integer NOT NULL,
    vendedor character varying(30),
    comissao double precision,
    codigo character varying(10)
);


ALTER TABLE public.vendedores OWNER TO postgres;

--
-- TOC entry 1896 (class 2606 OID 16525)
-- Dependencies: 1574 1574
-- Name: acesso_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY acesso
    ADD CONSTRAINT acesso_pkey PRIMARY KEY (id_user);


--
-- TOC entry 1900 (class 2606 OID 16529)
-- Dependencies: 1576 1576
-- Name: bases_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY bases
    ADD CONSTRAINT bases_pkey PRIMARY KEY (id_base);


--
-- TOC entry 1898 (class 2606 OID 16527)
-- Dependencies: 1575 1575
-- Name: calculadora_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY calculadora
    ADD CONSTRAINT calculadora_pkey PRIMARY KEY (id_calculadora);


--
-- TOC entry 1902 (class 2606 OID 16531)
-- Dependencies: 1577 1577
-- Name: canisters_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY canisters
    ADD CONSTRAINT canisters_pkey PRIMARY KEY (id_canister);


--
-- TOC entry 1931 (class 2606 OID 16551)
-- Dependencies: 1587 1587
-- Name: clientes_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY clientes
    ADD CONSTRAINT clientes_pkey PRIMARY KEY (id_cliente);


--
-- TOC entry 1965 (class 2606 OID 16579)
-- Dependencies: 1602 1602
-- Name: compras_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY compras
    ADD CONSTRAINT compras_pkey PRIMARY KEY (id_compra);


--
-- TOC entry 1963 (class 2606 OID 16577)
-- Dependencies: 1601 1601
-- Name: conector_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY conector
    ADD CONSTRAINT conector_pkey PRIMARY KEY (keyuser);


--
-- TOC entry 1905 (class 2606 OID 16533)
-- Dependencies: 1578 1578
-- Name: configuracao_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY configuracao
    ADD CONSTRAINT configuracao_pkey PRIMARY KEY (id_conf);


--
-- TOC entry 1976 (class 2606 OID 36651)
-- Dependencies: 1615 1615
-- Name: coranmte_sobra_pkey; Type: CONSTRAINT; Schema: public; Owner: coral; Tablespace: 
--

ALTER TABLE ONLY corante_sobra
    ADD CONSTRAINT coranmte_sobra_pkey PRIMARY KEY (id_corante);


--
-- TOC entry 1934 (class 2606 OID 16553)
-- Dependencies: 1588 1588
-- Name: corantes_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY corantes
    ADD CONSTRAINT corantes_pkey PRIMARY KEY (id_corante);


--
-- TOC entry 1909 (class 2606 OID 16535)
-- Dependencies: 1579 1579
-- Name: corespadrao_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY corespadrao
    ADD CONSTRAINT corespadrao_pkey PRIMARY KEY (id_cor);


--
-- TOC entry 1938 (class 2606 OID 16555)
-- Dependencies: 1589 1589
-- Name: coresperson_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY coresperson
    ADD CONSTRAINT coresperson_pkey PRIMARY KEY (id_cor);


--
-- TOC entry 1911 (class 2606 OID 16537)
-- Dependencies: 1580 1580
-- Name: descricaoestoque_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY descricaoestoque
    ADD CONSTRAINT descricaoestoque_pkey PRIMARY KEY (id_descrestoque);


--
-- TOC entry 1913 (class 2606 OID 16539)
-- Dependencies: 1581 1581
-- Name: embalagens_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY embalagens
    ADD CONSTRAINT embalagens_pkey PRIMARY KEY (id_emb);


--
-- TOC entry 1941 (class 2606 OID 16557)
-- Dependencies: 1590 1590
-- Name: estoque_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY estoque
    ADD CONSTRAINT estoque_pkey PRIMARY KEY (id_estoque);


--
-- TOC entry 1943 (class 2606 OID 16559)
-- Dependencies: 1591 1591
-- Name: formacaopreco_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY formacaopreco
    ADD CONSTRAINT formacaopreco_pkey PRIMARY KEY (id_formpreco);


--
-- TOC entry 1918 (class 2606 OID 16541)
-- Dependencies: 1582 1582
-- Name: frmpadrao_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY frmpadrao
    ADD CONSTRAINT frmpadrao_pkey PRIMARY KEY (id_formula);


--
-- TOC entry 1972 (class 2606 OID 16585)
-- Dependencies: 1606 1606
-- Name: frmperson_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY frmperson
    ADD CONSTRAINT frmperson_pkey PRIMARY KEY (id_formula);


--
-- TOC entry 1968 (class 2606 OID 16581)
-- Dependencies: 1603 1603
-- Name: itenscompra_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY itenscompra
    ADD CONSTRAINT itenscompra_pkey PRIMARY KEY (id_item_com);


--
-- TOC entry 1961 (class 2606 OID 16575)
-- Dependencies: 1600 1600
-- Name: itensvendas_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY itensvendas
    ADD CONSTRAINT itensvendas_pkey PRIMARY KEY (id_item_venda);


--
-- TOC entry 1945 (class 2606 OID 16561)
-- Dependencies: 1592 1592
-- Name: limitesbases_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY limitesbases
    ADD CONSTRAINT limitesbases_pkey PRIMARY KEY (id_limitebase);


--
-- TOC entry 1948 (class 2606 OID 16563)
-- Dependencies: 1593 1593
-- Name: linha_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY linha
    ADD CONSTRAINT linha_pkey PRIMARY KEY (id_linha);


--
-- TOC entry 1920 (class 2606 OID 16543)
-- Dependencies: 1583 1583
-- Name: maquinas_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY maquinas
    ADD CONSTRAINT maquinas_pkey PRIMARY KEY (id_maquina);


--
-- TOC entry 1922 (class 2606 OID 16545)
-- Dependencies: 1584 1584
-- Name: paises_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY paises
    ADD CONSTRAINT paises_pkey PRIMARY KEY (id_pais);


--
-- TOC entry 1974 (class 2606 OID 36643)
-- Dependencies: 1614 1614
-- Name: pin_pkey; Type: CONSTRAINT; Schema: public; Owner: coral; Tablespace: 
--

ALTER TABLE ONLY pin
    ADD CONSTRAINT pin_pkey PRIMARY KEY (codigo);


--
-- TOC entry 1925 (class 2606 OID 16547)
-- Dependencies: 1585 1585
-- Name: produtobase_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY produtobase
    ADD CONSTRAINT produtobase_pkey PRIMARY KEY (id_prodbase);


--
-- TOC entry 1950 (class 2606 OID 16565)
-- Dependencies: 1595 1595
-- Name: produtofinal_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY produtofinal
    ADD CONSTRAINT produtofinal_pkey PRIMARY KEY (id_prodfinal);


--
-- TOC entry 1952 (class 2606 OID 16567)
-- Dependencies: 1596 1596
-- Name: reaproveitaveis_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY reaproveitaveis
    ADD CONSTRAINT reaproveitaveis_pkey PRIMARY KEY (id_reap);


--
-- TOC entry 1954 (class 2606 OID 16569)
-- Dependencies: 1597 1597
-- Name: sensacao_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY sensacao
    ADD CONSTRAINT sensacao_pkey PRIMARY KEY (id_sensacao);


--
-- TOC entry 1956 (class 2606 OID 16571)
-- Dependencies: 1598 1598
-- Name: status_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY status
    ADD CONSTRAINT status_pkey PRIMARY KEY (id_status);


--
-- TOC entry 1928 (class 2606 OID 16549)
-- Dependencies: 1586 1586
-- Name: tabformulas_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY tabformulas
    ADD CONSTRAINT tabformulas_pkey PRIMARY KEY (id_tabformulas);


--
-- TOC entry 1970 (class 2606 OID 16583)
-- Dependencies: 1604 1604
-- Name: vendas_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY vendas
    ADD CONSTRAINT vendas_pkey PRIMARY KEY (id_venda);


--
-- TOC entry 1958 (class 2606 OID 16573)
-- Dependencies: 1599 1599
-- Name: vendedores_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres; Tablespace: 
--

ALTER TABLE ONLY vendedores
    ADD CONSTRAINT vendedores_pkey PRIMARY KEY (id_vendedor);


--
-- TOC entry 1929 (class 1259 OID 16516)
-- Dependencies: 1587
-- Name: clientes_nome; Type: INDEX; Schema: public; Owner: postgres; Tablespace: 
--

CREATE INDEX clientes_nome ON clientes USING btree (nome);


--
-- TOC entry 1932 (class 1259 OID 16523)
-- Dependencies: 1588
-- Name: corantes_canister; Type: INDEX; Schema: public; Owner: postgres; Tablespace: 
--

CREATE INDEX corantes_canister ON corantes USING btree (canister);


--
-- TOC entry 1906 (class 1259 OID 16509)
-- Dependencies: 1579
-- Name: corespadrao_cor2_id; Type: INDEX; Schema: public; Owner: postgres; Tablespace: 
--

CREATE INDEX corespadrao_cor2_id ON corespadrao USING btree (cor2_id);


--
-- TOC entry 1907 (class 1259 OID 16510)
-- Dependencies: 1579
-- Name: corespadrao_cor_id; Type: INDEX; Schema: public; Owner: postgres; Tablespace: 
--

CREATE UNIQUE INDEX corespadrao_cor_id ON corespadrao USING btree (cor_id);


--
-- TOC entry 1935 (class 1259 OID 16518)
-- Dependencies: 1589
-- Name: coresperson_cor2_id; Type: INDEX; Schema: public; Owner: postgres; Tablespace: 
--

CREATE INDEX coresperson_cor2_id ON coresperson USING btree (cor2_id);


--
-- TOC entry 1936 (class 1259 OID 16517)
-- Dependencies: 1589
-- Name: coresperson_cor_id; Type: INDEX; Schema: public; Owner: postgres; Tablespace: 
--

CREATE INDEX coresperson_cor_id ON coresperson USING btree (cor_id);


--
-- TOC entry 1939 (class 1259 OID 16519)
-- Dependencies: 1590 1590
-- Name: estoque_datahora; Type: INDEX; Schema: public; Owner: postgres; Tablespace: 
--

CREATE INDEX estoque_datahora ON estoque USING btree (data, hora);


--
-- TOC entry 1914 (class 1259 OID 16511)
-- Dependencies: 1582
-- Name: frmpadrao_cor_id; Type: INDEX; Schema: public; Owner: postgres; Tablespace: 
--

CREATE INDEX frmpadrao_cor_id ON frmpadrao USING btree (cor_id);


--
-- TOC entry 1915 (class 1259 OID 37951)
-- Dependencies: 1582 1582 1582 1582
-- Name: frmpadrao_id_linha_base_tag; Type: INDEX; Schema: public; Owner: postgres; Tablespace: 
--

CREATE UNIQUE INDEX frmpadrao_id_linha_base_tag ON frmpadrao USING btree (id_linha, cor_id, id_base, tag);


--
-- TOC entry 1916 (class 1259 OID 16512)
-- Dependencies: 1582
-- Name: frmpadrao_linha; Type: INDEX; Schema: public; Owner: postgres; Tablespace: 
--

CREATE INDEX frmpadrao_linha ON frmpadrao USING btree (id_linha);


--
-- TOC entry 1959 (class 1259 OID 16521)
-- Dependencies: 1600
-- Name: id_venda; Type: INDEX; Schema: public; Owner: postgres; Tablespace: 
--

CREATE INDEX id_venda ON itensvendas USING btree (id_venda);


--
-- TOC entry 1966 (class 1259 OID 16522)
-- Dependencies: 1603
-- Name: idcompra; Type: INDEX; Schema: public; Owner: postgres; Tablespace: 
--

CREATE INDEX idcompra ON itenscompra USING btree (id_compra);


--
-- TOC entry 1903 (class 1259 OID 16508)
-- Dependencies: 1577
-- Name: idmaquina; Type: INDEX; Schema: public; Owner: postgres; Tablespace: 
--

CREATE INDEX idmaquina ON canisters USING btree (id_maquina);


--
-- TOC entry 1946 (class 1259 OID 16520)
-- Dependencies: 1593
-- Name: linha_descr; Type: INDEX; Schema: public; Owner: postgres; Tablespace: 
--

CREATE INDEX linha_descr ON linha USING btree (descr);


--
-- TOC entry 1923 (class 1259 OID 16514)
-- Dependencies: 1585 1585 1585
-- Name: produtobase_lbe; Type: INDEX; Schema: public; Owner: postgres; Tablespace: 
--

CREATE INDEX produtobase_lbe ON produtobase USING btree (id_linha, id_base, id_emb);


--
-- TOC entry 1926 (class 1259 OID 16515)
-- Dependencies: 1586
-- Name: tabformulas_descricao; Type: INDEX; Schema: public; Owner: postgres; Tablespace: 
--

CREATE INDEX tabformulas_descricao ON tabformulas USING btree (descricao);


--
-- TOC entry 1981 (class 0 OID 0)
-- Dependencies: 5
-- Name: public; Type: ACL; Schema: -; Owner: postgres
--

REVOKE ALL ON SCHEMA public FROM PUBLIC;
REVOKE ALL ON SCHEMA public FROM postgres;
GRANT ALL ON SCHEMA public TO postgres;
GRANT ALL ON SCHEMA public TO PUBLIC;


--
-- TOC entry 1982 (class 0 OID 0)
-- Dependencies: 1578
-- Name: configuracao; Type: ACL; Schema: public; Owner: postgres
--

REVOKE ALL ON TABLE configuracao FROM PUBLIC;
REVOKE ALL ON TABLE configuracao FROM postgres;
GRANT SELECT ON TABLE configuracao TO postgres;
GRANT ALL ON TABLE configuracao TO coral;


-- Completed on 2021-03-26 12:01:16

--
-- PostgreSQL database dump complete
--

