-- src/sql/leitos/monitoramento.sql
-- Substitua esta consulta com a consulta SQL real do AGHU quando disponível.
SELECT 
    l.lto_id AS quarto,
    CASE 
        WHEN p.nome IS NOT NULL THEN p.nome
        ELSE 'DESOCUPADO'
    END AS nome_situacao,
    p.prontuario AS prontuario,
    p.sexo AS sexo,
    esp.nome AS especialidade,
    reg.regulados AS pacientes_regulados,
    int.data_internacao AS data_internacao,
    int.tempo_permanencia AS tempo_permanencia,
    res.perfil AS perfil_resistencia,
    prec.tipo AS tipo_precaucao,
    obs.descricao AS observacao
FROM aghu.ain_leitos l
LEFT JOIN aghu.ain_internacoes int ON int.lto_lto_id = l.lto_id AND int.ind_dthr_alta IS NULL
LEFT JOIN aghu.aip_pacientes p ON p.codigo = int.pac_codigo
-- Outros joins fictícios/exemplo
LEFT JOIN aghu.especialidades esp ON esp.seq = int.esp_seq
LEFT JOIN aghu.regulacoes reg ON reg.pac_codigo = p.codigo
LEFT JOIN aghu.perfis_resistencia res ON res.pac_codigo = p.codigo
LEFT JOIN aghu.precaucoes prec ON prec.pac_codigo = p.codigo
LEFT JOIN aghu.observacoes obs ON obs.pac_codigo = p.codigo
ORDER BY l.lto_id;
